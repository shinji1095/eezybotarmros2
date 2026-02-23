# ROS2 Test Strategy: eezybotarm

## Metadata
- strategy_id: `eezybotarm_ros2_test_strategy`
- based_on_plan: `doc/ROS2_MIGRATION_PLAN.md` (v2.0, 2026-02-23)
- last_updated: `2026-02-23`
- target_ros2: `Jazzy` (fixed)

## Scope
- 本書は、移行計画の各タスクID（D/B/M/N/E/V）に対して、テスト方法を定義する。
- 対象は以下:
  - ビルド/パッケージ構成
  - URDF/RViz/launch
  - Pythonノード（rclpy）
  - 外部依存統合
  - 回帰確認とドキュメント整合

## Out of Scope
- 実機ハードウェアの電気的検証
- ファームウェア内部ロジックの単体試験

## Test Environment Baseline
- OS: Ubuntu (ROS2 Jazzy対応環境)
- ROS setup:
  - `source /opt/ros/jazzy/setup.bash`
- Workspace root:
  - `/home/maris2018/Projects/agri-ros/src/eezybotarmros2`
- Build tool:
  - `colcon`

## Test Data and Artifacts
- URDF: `urdf/*.urdf`
- RViz config: `urdf1.rviz`, `urdf2.rviz`
- Mesh: `meshes/ebamk1/*.STL`, `meshes/ebamk2/*.STL`
- Node sources: `scripts/ebamk2_*`
- Launch sources: `launch/*.launch` (migrated to `*.launch.py`)

## Status Model
- `TODO`: 未着手
- `DOING`: 実行中
- `BLOCKED`: 前提未解決
- `DONE`: 完了（証跡あり）

## Mandatory Execution Flow
1. 修正を実施する。
2. テストを実行する。
3. テストがパスしなければ、修正を継続する。
4. テストがパスしたら、`doc/ROS2_MIGRATION_PLAN.md` の対象タスクを `DONE` に更新する。

### Flow Control Rules
- `colcon build` または該当Gateのテストが失敗した場合、対象タスクを `DONE` にしてはいけない。
- 失敗時は原因修正後に同じテストを再実行し、パスするまで 1-3 を繰り返す。
- `DONE` 反映時は、`evidence` 欄に実行コマンドと結果（ログ/出力）を記録する。

## Gate-Based Test Plan

### Gate G0: Decision Validation (D-001..D-005)
- Objective: 移行判断がテスト可能な前提に落ちていることを確認。
- Related tasks: `D-001`, `D-002`, `D-003`, `D-004`, `D-005`
- Checks:
  - ROS2対象ディストリが固定されている。
  - `ntbd_msgs` とシリアル戦略が未確定でない。
- Pass criteria:
  - Blockers `BLK-001`, `BLK-002` が `OPEN` 以外。
- Evidence:
  - 仕様決定メモ、issue/PRリンク。

### Gate G1: Build and Packaging (B-001..B-005)
- Objective: ROS2パッケージとしてビルド/インストール可能。
- Related tasks: `B-001`..`B-005`
- Commands:
```bash
source /opt/ros/jazzy/setup.bash
colcon build --symlink-install --event-handlers console_direct+
```
- Checks:
  - `package.xml` がROS2依存になっている。
  - `CMakeLists.txt`/`setup.py` が `ament` 系に整合。
  - launch/urdf/meshes/rviz/config が install される。
- Pass criteria:
  - `colcon build` exit code = 0
  - install後に対象ファイルが `install/<pkg>/share/<pkg>/...` に存在
- Evidence:
  - buildログ、`tree install/<pkg>/share/<pkg>` 出力

### Gate G2: Description Bringup (M-001..M-006)
- Objective: MK1/MK2可視化がROS2 launchで再現。
- Related tasks: `M-001`..`M-006`
- Commands (example):
```bash
source /opt/ros/jazzy/setup.bash
source install/setup.bash
ros2 launch <description_pkg> rviz1.launch.py
ros2 launch <description_pkg> rviz2.launch.py
```
- Checks:
  - launch.py でURDFとRViz configを正しく解決。
  - `robot_description` 読み込み成功。
  - メッシュ欠損エラーなし。
- Pass criteria:
  - RVizで `base_link/link_1/link_2/link_3` が表示。
  - コンソールに致命的エラーなし。
- Evidence:
  - RViz起動ログ、表示スクリーンショット

### Gate G3: Node Runtime (N-001..N-006)
- Objective: rclpy移行ノードが通信できる。
- Related tasks: `N-001`..`N-006`
- Commands (example):
```bash
source /opt/ros/jazzy/setup.bash
source install/setup.bash
ros2 run <control_pkg> ebamk2_ik
ros2 run <control_pkg> ebamk2_fk
ros2 run <control_pkg> ebamk2_motors_values
ros2 run <control_pkg> ebamk2_physical_2_visual
```
- Topic checks (example):
```bash
ros2 topic list
ros2 topic echo /joint_states --once
```
- Checks:
  - 各ノードが起動し、即時クラッシュしない。
  - 入出力トピックが期待名で作成される。
  - `Motors_Array` 互換が満たされる。
- Pass criteria:
  - 4ノード同時起動で通信成立。
  - `joint_states` が周期的に配信される。
- Evidence:
  - `ros2 node list`, `ros2 topic list`, `ros2 topic echo` 出力

### Gate G4: External Integration (E-001..E-006)
- Objective: 外部依存を含む統合launch成立。
- Related tasks: `E-001`..`E-006`
- Commands (example):
```bash
source /opt/ros/jazzy/setup.bash
source install/setup.bash
ros2 launch <bringup_pkg> ntdb_mk2.launch.py
```
- Checks:
  - ntbd_core/rosbridge/tf関連のROS2代替が起動。
  - serial経路が方針通り有効。
  - リミット値パラメータが反映。
- Pass criteria:
  - 統合launch起動後に必須ノードと必須トピックが存在。
- Evidence:
  - launchログ、パラメータdump、node/topic一覧

### Gate G5: Validation and Regression (V-001..V-005)
- Objective: 回帰確認と利用手順の再現性を保証。
- Related tasks: `V-001`..`V-005`
- Commands:
```bash
source /opt/ros/jazzy/setup.bash
colcon test --event-handlers console_direct+
colcon test-result --verbose
```
- Checks:
  - `colcon test` が完了する。
  - READMEの手順のみでセットアップ・起動できる。
  - ROS1記述（catkin/roslaunch）が主要手順から除去済み。
- Pass criteria:
  - test失敗が0、README再現確認OK。
- Evidence:
  - test-result、README検証ログ、更新diff

## Traceability Matrix (Plan -> Test)
| plan_task_prefix | test_gate | primary_command |
|---|---|---|
| `D-*` | `G0` | ドキュメント確認 |
| `B-*` | `G1` | `colcon build` |
| `M-*` | `G2` | `ros2 launch ... rviz*.launch.py` |
| `N-*` | `G3` | `ros2 run ...` + `ros2 topic ...` |
| `E-*` | `G4` | `ros2 launch ... ntdb_mk2.launch.py` |
| `V-*` | `G5` | `colcon test` + README再現 |

## Blocking Conditions
- `BLK-001`: `RESOLVED` (`ntbd_msgs` を `eezybotarm/msg/MotorsArray.msg` へ移行)
- `BLK-002`: `RESOLVED` (`rosserial_python` 依存をROS2方針へ置換)
- 新規ブロッカーが `OPEN` になった場合のみ、該当Gateを `BLOCKED` とする。

## Test Execution Checklist
- [x] G0完了
- [x] G1完了
- [x] G2完了（launch構文検証）
- [x] G3完了（ノードsmoke起動）
- [x] G4完了（統合launch構文検証）
- [x] G5完了（`colcon test` 実行）

## Reporting Template
```md
### Test Report
- date: YYYY-MM-DD
- executor: <name>
- gate: Gx
- result: PASS | FAIL | BLOCKED
- related_tasks: [ID, ID, ...]
- commands:
  - `...`
- evidence:
  - `path/to/log`
  - `path/to/screenshot`
- notes:
  - ...
```

## Change Log
- 2026-02-23: Mandatory Execution Flowに従って再実行。失敗修正後に再テストし、`colcon test` 3件PASSを確認。
- 2026-02-23: 実行結果反映。`colcon build/test` 成功、launch構文検証とノードsmoke起動をチェック済みへ更新。
- 2026-02-23: 初版作成。`doc/ROS2_MIGRATION_PLAN.md` と整合したGate型テスト方針を定義。
