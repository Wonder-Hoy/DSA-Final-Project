# Standard Test Cases (Shared Dataset Verification)

**Tester:** Heart B. Albayalde
**Role:** Testing and Documentation Lead    
**Branch:** `testing-and-documentation-lead`

Note: All groups must test their search engine against `dataset/docs/` (**30 documents**, ~2,855 total words, ~1,164 unique words). Because every group uses the same files, your top results and autocorrect suggestions should closely match the expected outputs below.

---

## 1. Search & Ranking Test Queries

| Test ID | Test Query | Expected Top #1 Document| Other Expected Top Matches | Actual Output | Status | Notes |
| :---- | :--- | :--- | :--- |:--- | :--- | :--- |
| `RT01` | `dijkstra`        | `doc10_dijkstra_shortest_path.txt`        | `doc24_routing_protocols.txt`, `doc06_heaps_priority_queues.txt`           |`doc10_dijkstra_shortest_path.txt` |  Passed | Other expected top matches also appeared|
| `RT02` | `binary search`   | `doc08_binary_search_algorithm.txt`       | `doc04_binary_search_trees.txt`, `doc09_graph_traversal_bfs_dfs.txt`       |`doc08_binary_search_algorithm.txt`|  Passed | Other expected top matches also appeared|
| `RT03` | `cache memory`    | `doc15_cache_memory_hierarchy.txt`        | `doc20_virtual_memory_paging.txt`, `doc14_cpu_architecture_pipelining.txt` | `doc15_cache_memory_hierarchy.txt`         |  Passed | Other expected top matches also appeared|
| `RT04` | `inverted index`  | `doc28_search_engines_inverted_index.txt` | `doc03_hash_tables.txt`, `doc27_relational_databases_sql.txt`              |`doc28_search_engines_inverted_index.txt`|  Passed | Other expected top matches also appeared|
| `RT05` | `microcontroller` | `doc13_microcontrollers_and_arduino.txt`  | `doc17_fpga_and_verilog.txt`                                               |`doc13_microcontrollers_and_arduino.txt` |  Passed | Other expected top matches also appeared|

---

## 2. Autocomplete (Prefix) Test Cases

| Test ID | Typed Prefix | Expected Suggestions| Actual Output | Status | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `AP01` | `alg`        | `algorithms`, `algorithm`, `algebra`           |`algorithms`, `algorithm`, `algebra` |  Passed | None |
| `AP02` | `bin`        | `binary`                                       |`binary` |  Passed | None |
| `AP03` | `net`        | `network`, `networks`, `networking`            |`network`, `networks`, `networking`   |  Passed | None |
| `AP04` | `mem`        | `memory`, `memoization`                        |`memory`, `memoization`   |  Passed | None |

---

## 3. Autocorrect (Typo) Test Cases

| Test ID | Misspelled Input | Expected Correction | Edit Distance | Actual Output | Status | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `AT01` | `algoritm`       | `algorithm`         |       1       |`algorithm`  | Passed | None |
| `AT02` | `dijksta`        | `dijkstra`          |       1       |`dijkstra`  | Passed | None |
| `AT03` | `binaary`        | `binary`            |       1       | `binary`  | Passed | None |
| `AT04` | `microcontroler` | `microcontroller`   |       1       |`microcontroller` |  Passed | None |
| `AT05` | `databse`        | `database`          |       1       |`database` | Passed | None |
| `AT06` | `compilor`       | `compiler`          |       1       |`compiler`  | Passed | None |
| `AT07` | `netwrok`        | `network`           |       2       |`network`  | Passed | None |

## GUI & Integration (Combined Flow)
| Test ID | Test Steps | Expected Output | Actual Output | Status | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `GUI01` | Type typo → click suggestion → click Search | Dropdown appears, corrected query runs, ranked results display | Dropdown appears, corrected query runs, ranked results display  | Passed | None |

---

## Bug Report Summary
| Bug ID | Module | Description | Steps to Reproduce | Status |
| :--- | :--- | :--- | :--- | :--- |
| `BUG01` | 
