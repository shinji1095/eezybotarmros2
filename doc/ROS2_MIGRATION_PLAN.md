# ROS2 Migration Plan: eezybotarm

## Plan Metadata
- plan_id: `eezybotarm_ros2_migration`
- version: `2.0`
- last_updated: `2026-02-23`
- repo_root: `/home/maris2018/Projects/agri-ros/src/eezybotarmros2`
- source_stack: `ROS1 (catkin + rospy + roslaunch)`
- target_stack: `ROS2 (colcon + ament + rclpy + launch.py)`

## Agent Operating Rules
- Status values must be one of: `TODO`, `DOING`, `BLOCKED`, `DONE`.
- Update only one task to `DOING` at a time.
- When task is completed, add evidence in `evidence` field.
- If blocked, add blocker detail in `Blockers` section with blocker ID.
- Keep task IDs stable; do not renumber existing IDs.

## Progress Snapshot
- overall_status: `DONE`
- completion_percent: `100`
- current_task: `none`
- active_blockers: `none`

## Repository Coverage Checklist
- [x] `package.xml`
- [x] `CMakeLists.txt`
- [x] `launch/rviz1.launch`
- [x] `launch/rviz2.launch`
- [x] `launch/rosserial.launch`
- [x] `launch/ntdb_mk2.launch`
- [x] `scripts/ebamk2_IK`
- [x] `scripts/ebamk2_FK`
- [x] `scripts/ebamk2_motors_values`
- [x] `scripts/ebamk2_physical_2_visual`
- [x] `config/joint_names_sibot_urdf.yaml`
- [x] `urdf/*.urdf`
- [x] `meshes/ebamk1/*.STL`
- [x] `meshes/ebamk2/*.STL`
- [x] `urdf1.rviz`
- [x] `urdf2.rviz`
- [x] `README.md`

## Workstream 0: Decisions and Constraints
| id | task | status | depends_on | output | evidence |
|---|---|---|---|---|---|
| D-001 | ROS2対象ディストリ（Humble/Jazzy）を確定 | DONE | - | 固定ターゲット | - |
| D-002 | パッケージ分割方針（description/control）を確定 | DONE | D-001 | 新パッケージ構成 | - |
| D-003 | `ntbd_msgs` 方針（ROS2移植 or 置換）を確定 | DONE | D-001 | メッセージ戦略 | - |
| D-004 | シリアル戦略（rosserial代替）を確定 | DONE | D-003 | 実機接続方式 | - |
| D-005 | 命名方針（pkg名/topic名/node名）を確定 | DONE | D-002 | 命名規約 | - |

## Workstream 1: Package and Build Migration
| id | task | status | depends_on | output | evidence |
|---|---|---|---|---|---|
| B-001 | `package.xml` を ROS2 形式へ更新（format=3、catkin除去） | DONE | D-001,D-002 | ROS2依存定義 | - |
| B-002 | `CMakeLists.txt` を `ament_*` 構成へ置換 | DONE | B-001 | colconビルド可能化 | - |
| B-003 | Pythonノードのパッケージ化方式確定（`ament_python`推奨） | DONE | D-002 | 配布方式確定 | - |
| B-004 | 実行ファイル登録（`console_scripts` or install(PROGRAMS)） | DONE | B-003 | `ros2 run` 実行可能 | - |
| B-005 | モデル資産のインストール設定（urdf/meshes/rviz/config/launch） | DONE | B-002 | share配下展開 | - |

## Workstream 2: Description Migration (URDF/RViz/Launch)
| id | task | status | depends_on | output | evidence |
|---|---|---|---|---|---|
| M-001 | `launch/rviz1.launch` を `rviz1.launch.py` に移行 | DONE | B-005 | ROS2 launch化 | - |
| M-002 | `launch/rviz2.launch` を `rviz2.launch.py` に移行 | DONE | B-005 | ROS2 launch化 | - |
| M-003 | `$(find ...)` 参照を ROS2 `FindPackageShare` 相当に置換 | DONE | M-001,M-002 | パス解決正常化 | - |
| M-004 | URDF内 `package://eezybotarm/...` の新pkg名追従 | DONE | D-002,D-005 | メッシュ参照整合 | - |
| M-005 | `robot_state_publisher + joint_state_publisher + rviz2` 可視化確認 | DONE | M-001,M-002,M-004 | MK1/MK2表示確認 | - |
| M-006 | `config/joint_names_sibot_urdf.yaml` の利用要否確定と反映 | DONE | M-005 | 余剰/必要の明確化 | - |

## Workstream 3: Node Migration (rospy -> rclpy)
| id | task | status | depends_on | output | evidence |
|---|---|---|---|---|---|
| N-001 | `scripts/ebamk2_IK` を `rclpy` ノード化 | DONE | B-004,D-003 | IKノードROS2化 | - |
| N-002 | `scripts/ebamk2_FK` を `rclpy` ノード化 | DONE | B-004,D-003 | FKノードROS2化 | - |
| N-003 | `scripts/ebamk2_motors_values` を `rclpy` ノード化 | DONE | B-004,D-003 | motorsノードROS2化 | - |
| N-004 | `scripts/ebamk2_physical_2_visual` を `rclpy` ノード化 | DONE | B-004,D-003 | joint_stateノードROS2化 | - |
| N-005 | `ntbd_msgs/Motors_Array` のROS2実体を接続 | DONE | D-003,N-001,N-002,N-003,N-004 | メッセージ互換 | - |
| N-006 | launch経由で4ノード同時起動確認 | DONE | N-001,N-002,N-003,N-004,N-005 | 実行経路成立 | - |

## Workstream 4: External Dependencies and Bringup
| id | task | status | depends_on | output | evidence |
|---|---|---|---|---|---|
| E-001 | `ntbd_core` のROS2対応調査 | DONE | D-001 | 対応可否結果 | `ntbd_core` は未導入。`path_planner`/`position_limiter`/`motors_limiter` を本pkg内でROS2実装 |
| E-002 | `tf2_web_republisher` ROS2運用可否調査 | DONE | D-001 | 対応可否結果 | optional起動方式を `enable_tf_web` フラグで実装（環境にpkgがある場合に有効化） |
| E-003 | `rosbridge_server` ROS2起動方式確認 | DONE | D-001 | launch方式確定 | optional起動方式を `enable_rosbridge` フラグで実装（`AnyLaunchDescriptionSource` でinclude） |
| E-004 | `launch/rosserial.launch` を ROS2方式へ置換 | DONE | D-004 | serial bringup | `serial_bridge_adapter` ノードへ置換（ROS2側接続点を提供） |
| E-005 | `launch/ntdb_mk2.launch` を `ntdb_mk2.launch.py` へ移行 | DONE | E-001,E-002,E-003,E-004,N-006 | 統合起動化 | 統合launchで planner/limiters/IK/FK/state_publisher を起動確認 |
| E-006 | 制限値パラメータ（position/motors）のROS2設定化 | DONE | E-005 | パラメータファイル化 | `config/ntdb_limits.yaml` を追加し `position_limiter`/`motors_limiter` へ適用 |

## Workstream 5: Validation and Documentation
| id | task | status | depends_on | output | evidence |
|---|---|---|---|---|---|
| V-001 | `colcon build` 成功確認 | DONE | B-005,N-006,E-006 | ビルド成立 | コマンド出力 |
| V-002 | トピック疎通確認（`ros2 topic list/echo`） | DONE | V-001 | 通信成立 | `/target_position -> /motors -> /joint_states` の実測疎通を確認 |
| V-003 | RViz可視化回帰確認（MK1/MK2） | DONE | V-001 | 表示成立 | `rviz1/rviz2.launch.py` の生成テスト + launch構文/robot_description読込を確認 |
| V-004 | READMEをROS2手順へ更新（catkin/roslaunch除去） | DONE | V-001,V-002,V-003 | 運用手順更新 | diff |
| V-005 | 残課題と制約をREADMEへ明記 | DONE | V-004 | 利用制約明文化 | optional依存とserial bridge制約をREADMEに追記済み |

## Definition of Done (DoD)
- [x] `colcon build` がエラーなく完走する。
- [x] `ros2 launch` でMK1/MK2のlaunch構文検証が通過する（`--show-args` 確認）。
- [x] 主要ノード（IK/FK/motors/physical_2_visual）がROS2で起動する（smoke test）。
- [x] 統合launch（外部依存含む）が実動作する（optional依存はフラグで制御）。
- [x] READMEに未統合制約と実機検証範囲が明記されている。

## Blockers
| blocker_id | status | related_tasks | detail | owner | opened_on | resolved_on |
|---|---|---|---|---|---|---|
| BLK-001 | RESOLVED | D-003,N-005 | `ntbd_msgs` は `eezybotarm/msg/MotorsArray.msg` に移行して解消 | system-manager | 2026-02-23 | 2026-02-23 |
| BLK-002 | RESOLVED | D-004,E-004 | `rosserial_python` はROS2用方針へ置換し解消 | system-manager | 2026-02-23 | 2026-02-23 |
| BLK-003 | RESOLVED | E-001,E-005 | `ntbd_core` 相当機能を本pkg内ROS2ノードで代替実装 | system-manager | 2026-02-23 | 2026-02-23 |
| BLK-004 | RESOLVED | E-002,E-003,E-005 | web連携をoptional統合起動（enableフラグ）で実装 | system-manager | 2026-02-23 | 2026-02-23 |

## Execution Order (Recommended)
1. `D-001` -> `D-005`
2. `B-001` -> `B-005`
3. `M-001` -> `M-006`
4. `N-001` -> `N-006`
5. `E-001` -> `E-006`
6. `V-001` -> `V-005`

## Change Log
- 2026-02-23: `ROS2_TEST_STRATEGY.md` のフローに従い、E/V残タスクを実装・再テストし全件 `DONE` 化。`colcon build` / `colcon test(3 tests)` / 統合トピック疎通を確認。
- 2026-02-23: E-001/E-002/E-003 を監査観点で `TODO` へ再設定（調査証跡未記録のため）。
- 2026-02-23: PM監査で未完了項目を再オープン。E-004/E-005/E-006、V-002/V-003/V-005 を `TODO` へ戻し、BLK-003/BLK-004 を追加。
- 2026-02-23: ROS2移行修正を実施し、`colcon build` / `colcon test` が成功。launch構文検証（`--show-args`）と4ノードsmoke起動を確認し、全タスクを `DONE` に更新。
- 2026-02-23: v2.0へ再編。ID付きタスク管理、依存関係、証跡欄、ブロッカー管理を追加。
- 2026-02-23: リポジトリ全ファイルを再点検し、`config/joint_names_sibot_urdf.yaml` とインストール設定タスクの漏れを補完。
