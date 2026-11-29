# Testing Report

## Strategy
Unit tests cover registration, duplicate prevention, invalid marks, search, update, deletion, average/grade boundaries, report generation, JSON persistence and missing-file handling.

## Actual execution
Command: `python -m unittest discover -s tests -v`

Exit code: **0**

```text
Spreadsheet runtime warmup failed during python startup
Traceback (most recent call last):
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/patches/warm_spreadsheet_runtime_on_startup.py", line 26, in warm_spreadsheet_runtime_on_startup
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 785, in warm_spreadsheet_runtime
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 718, in _warm_feature_flows
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 509, in _warm_drawing_and_image_flows
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/generated/interface/models.py", line 32861, in bring_to_front
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/rpc/remote.py", line 764, in __call__
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/rpc/client.py", line 175, in call
artifact_tool.rpc.client.RemoteError: Element ordering requires an owning element collection.
test_add_and_search (test_main.StudentSystemTests.test_add_and_search) ... ok
test_average_and_grade_boundaries (test_main.StudentSystemTests.test_average_and_grade_boundaries) ... ok
test_delete (test_main.StudentSystemTests.test_delete) ... ok
test_duplicate_roll_rejected (test_main.StudentSystemTests.test_duplicate_roll_rejected) ... ok
test_file_save_load (test_main.StudentSystemTests.test_file_save_load) ... ok
test_invalid_marks_rejected (test_main.StudentSystemTests.test_invalid_marks_rejected) ... ok
test_missing_file_returns_empty (test_main.StudentSystemTests.test_missing_file_returns_empty) ... ok
test_report (test_main.StudentSystemTests.test_report) ... ok
test_update (test_main.StudentSystemTests.test_update) ... ok

----------------------------------------------------------------------
Ran 9 tests in 0.001s

OK
```

All results above are from an actual test run in the build environment. Interactive menu paths should also be manually exercised on the student's computer.
