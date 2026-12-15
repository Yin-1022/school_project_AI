"""Read-only analysis of explicit_attack_v1 / rl_v2 rollouts."""
import argparse
import csv
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

ACTIONS = ('Hold', 'Advance', 'StrafeLeft', 'StrafeRight', 'EvadeBack',
           'Retreat', 'SearchTurnLeft', 'SearchTurnRight', 'PatrolStepLeft',
           'PatrolStepRight', 'Attack1', 'Attack2')
STRAFE = {2, 3}
ATTACK2 = 11
FIELDS = ('final_action_id', 'actor_policy_step', 'frame_id_end', 'done',
          'map_id', 'action_rejected', 'action_mask', 'probs', 'ue_att2_end',
          'ue_player_damage', 'ue_boss_damage', 'reward_high', 'reward_medium', 'reward_low')


def load_chunks(root, reward_version):
    paths = list(root.glob('*.npz')) + list((root / 'processed').glob('*.npz'))
    if len({p.name for p in paths}) != len(paths):
        raise ValueError('Duplicate filenames in root/processed; resolve before analysis')
    if not paths:
        raise FileNotFoundError(f'No NPZ files in {root} or processed/')
    chunks = defaultdict(list)
    for path in paths:
        with np.load(path, allow_pickle=False) as d:
            for key, expected in [
                ('action_space_version', 'explicit_attack_v1'),
                ('action_mask_mode', 'rl_v2'),
                ('reward_version', reward_version),
            ]:
                if key not in d.files or d[key].item() != expected:
                    raise ValueError(f'{path}: incompatible {key}')
            actor = str(d['actor_id'].item())
            rows = {k: d[k] for k in FIELDS}
            n = len(rows['done'])
            if not n or any(len(v) != n for v in rows.values()):
                raise ValueError(f'{path}: invalid row lengths')
            if rows['action_mask'].shape != (n, len(ACTIONS)) or rows['probs'].shape != (n, len(ACTIONS)):
                raise ValueError(f'{path}: invalid action dimension')
            if np.any((rows['final_action_id'] < 0) | (rows['final_action_id'] >= len(ACTIONS))):
                raise ValueError(f'{path}: invalid action IDs')
            if not np.isfinite(rows['probs']).all():
                raise ValueError(f'{path}: invalid probabilities')
            # Load only boundary observations into retained memory, not the full image history.
            first_frame = d['frames'][0].copy() if 'frames' in d.files else None
            first_extra = d['extra'][0].copy()
            boot_frame = d['bootstrap_frames'].copy() if 'bootstrap_frames' in d.files else None
            boot_extra = d['bootstrap_extra'].copy() if 'bootstrap_extra' in d.files else None
            chunks[actor].append((int(path.stem.rsplit('_', 1)[1]), path, rows,
                                  first_frame, first_extra, boot_frame, boot_extra))
    return chunks


def equal(a, b):
    return a is not None and b is not None and np.array_equal(a, b)


def build_episodes(chunks):
    episodes, incomplete = [], 0
    for actor, files in sorted(chunks.items()):
        pending, prev = [], None
        for chunk in sorted(files, key=lambda c: c[0]):
            _, path, data, first_frame, first_extra, _, _ = chunk
            if pending:
                connected = (prev is not None and equal(prev[5], first_frame)
                             and equal(prev[6], first_extra)
                             and pending[-1]['map_id'] == data['map_id'][0]
                             and pending[-1]['frame_id_end'] < data['frame_id_end'][0])
                if not connected:
                    incomplete += len(pending)
                    pending = []
            for i in range(len(data['done'])):
                row = {k: v[i] for k, v in data.items()}
                if pending and (row['map_id'] != pending[-1]['map_id'] or
                                row['frame_id_end'] <= pending[-1]['frame_id_end']):
                    incomplete += len(pending)
                    pending = []
                row['actor'] = actor
                pending.append(row)
                if row['done']:
                    episodes.append(pending)
                    pending = []
            prev = chunk
        incomplete += len(pending)
    return episodes, incomplete


GROUPS = {
    'Early (1-9)': (1, 9),
    'Middle (10-19)': (10, 19),
    'Late (20-25)': (20, 25),
    'Stage4 (26-35)': (26, 35),
    'Stage5 (36-50)': (36, 50),
}

def group(step):
    for name, (start, end) in GROUPS.items():
        if start <= step <= end:
            return name
    return None


def pct(n, d):
    return f'{100*n/d:.2f}%' if d else 'N/A'


def mean(values):
    return f'{np.mean(values):.4f}' if len(values) else 'N/A'


def reward(row):
    return sum(float(row[k]) for k in ('reward_high', 'reward_medium', 'reward_low'))


def net(row):
    return float(row['ue_player_damage']) / 100 - float(row['ue_boss_damage']) / 500


def analyze(episodes, out):
    groups = defaultdict(list)
    pairs = defaultdict(list)
    runs = defaultdict(list)
    for ep in episodes:
        run, run_group = 0, None
        for i, row in enumerate(ep):
            g = group(int(row['actor_policy_step']))
            a = int(row['final_action_id'])
            if run and (a != ATTACK2 or g != run_group):
                runs[run_group].append(run)
                run = 0
            if g is None:
                continue
            groups[g].append(row)
            if a == ATTACK2:
                run += 1
                run_group = g
            if i:
                prev = ep[i-1]
                # No cross-policy-step pair: avoids mixing checkpoint comparisons.
                if prev['actor_policy_step'] == row['actor_policy_step'] and not prev['action_rejected'] and not row['action_rejected']:
                    pairs[g].append((prev, row))
        if run:
            runs[run_group].append(run)
    out.mkdir(parents=True, exist_ok=True)
    for g in GROUPS:
        rows, pp = groups[g], pairs[g]
        if not rows:
            continue
        counts = Counter(int(r['final_action_id']) for r in rows)
        matrix = np.zeros((len(ACTIONS), len(ACTIONS)), dtype=int)
        for p, r in pp:
            matrix[int(p['final_action_id']), int(r['final_action_id'])] += 1
        prefix = g.split()[0].lower()
        for name, values in [('counts', matrix), ('probabilities', np.divide(matrix, matrix.sum(axis=1, keepdims=True), out=np.zeros_like(matrix, dtype=float), where=matrix.sum(axis=1, keepdims=True)!=0))]:
            with (out / f'{prefix}_transition_{name}.csv').open('w', newline='', encoding='utf-8-sig') as f:
                w = csv.writer(f); w.writerow(['previous/next', *ACTIONS])
                w.writerows([a, *v] for a, v in zip(ACTIONS, values))
        eligible = [(p,r) for p,r in pp if r['action_mask'][ATTACK2]]
        after = [(p,r) for p,r in eligible if int(p['final_action_id']) in STRAFE]
        base = sum(int(r['final_action_id']) == ATTACK2 for _,r in eligible)
        combo = sum(int(r['final_action_id']) == ATTACK2 for _,r in after)
        lift = (combo/len(after))/(base/len(eligible)) if after and base else None
        print(f'\n=== {g} | rows={len(rows)} | valid pairs={len(pp)} ===')
        for a in range(len(ACTIONS)):
            print(f'{ACTIONS[a]:18} {counts[a]:4}  {pct(counts[a],len(rows))}')
        print(f'P(Attack2 | eligible pair): {base}/{len(eligible)} = {pct(base,len(eligible))}')
        print(f'P(Attack2 | Strafe, eligible): {combo}/{len(after)} = {pct(combo,len(after))}')
        print(f'Lift: {lift:.3f}' if lift is not None else 'Lift: N/A')
        print('Mean stored Attack2 probability (eligible pairs):', mean([r['probs'][ATTACK2] for _,r in eligible]))
        print('Mean stored Attack2 probability (after Strafe):', mean([r['probs'][ATTACK2] for _,r in after]))
        rr = runs[g]
        print(f'Attack2 runs: {len(rr)}, repeated runs: {sum(n>=2 for n in rr)}, longest: {max(rr,default=0)}')
        with (out / f'{prefix}_attack2_by_previous.csv').open('w', newline='', encoding='utf-8-sig') as f:
            w = csv.writer(f)
            w.writerow(['previous','attempts','att2_end_observed','hits_among_end_observed','hit_rate','mean_attack_damage','mean_attack_net','mean_attack_medium','mean_pair_reward_excluding_high'])
            for label, ids in [('Strafe combined', STRAFE), ('Non-Strafe', set(range(len(ACTIONS)))-STRAFE), *[(a,{i}) for i,a in enumerate(ACTIONS)]]:
                selected = [(p,r) for p,r in pp if int(p['final_action_id']) in ids and int(r['final_action_id']) == ATTACK2]
                ended = [r for _,r in selected if r['ue_att2_end']]
                hits = sum(r['ue_player_damage']>0 for r in ended)
                vals = [label,len(selected),len(ended),hits,pct(hits,len(ended)),mean([r['ue_player_damage'] for _,r in selected]),mean([net(r) for _,r in selected]),mean([r['reward_medium'] for _,r in selected]),mean([reward(p)+reward(r)-float(p['reward_high'])-float(r['reward_high']) for p,r in selected])]
                w.writerow(vals)
                if label in ('Strafe combined','Non-Strafe'):
                    print(f'{label} -> Attack2: attempts={len(selected)}, end-observed hits={hits}/{len(ended)} ({pct(hits,len(ended))}), mean attack damage={vals[5]}, pair reward excl. terminal={vals[8]}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)

    parser.add_argument(
        '--reward-version',
        choices=['reward_v2', 'reward_v3'],
        default='reward_v3',
    )
    parser.add_argument('--root', type=Path)
    parser.add_argument('--out', type=Path)
    parser.add_argument(
        '--training-run',
        choices=['controlled', 'curriculum'],
        default='controlled',
    )

    args = parser.parse_args()

    suffix = (
        ''
        if args.training_run == 'controlled'
        else f'_{args.training_run}'
    )

    root = args.root or Path(
        f'data/rollouts/rollouts_explicit_attack_v1_rl_v2_'
        f'{args.reward_version}{suffix}'
    )

    out = args.out or Path(
        f'logs/action_transition_analysis_{args.reward_version}{suffix}'
    )

    episodes, incomplete = build_episodes(
        load_chunks(root, args.reward_version)
    )

    print(f'Reward version: {args.reward_version}')
    print(f'Training run: {args.training_run}')
    print(
        f'Terminal-ended segments: {len(episodes)} | '
        f'rows: {sum(map(len, episodes))} | '
        f'discarded unclosed rows: {incomplete}'
    )
    print(
        'Note: segment starts are not independently verified '
        '(no episode ID/start marker).'
    )

    analyze(episodes, out)
    print(f'CSV output: {out}')


if __name__ == '__main__':
    main()
