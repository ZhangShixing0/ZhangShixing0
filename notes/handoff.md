# The spreadsheet and the document give different account numbers. Which one wins?

ZhangShixing0 · November 24, 2026

I built a Feishu group where one AI assistant checks the source documents and another drafts from the confirmed fields. I wanted to know what happens just before that handoff. If a spreadsheet already has an account number and a new document gives a different one, does the new value overwrite the old one?

I reran a test from the public repository. It creates a temporary Excel workbook, writes the fictional value `old-account` to cell D2 of the case sheet (`案件表`), and reads it back. The test then supplies `new-account` as a second candidate for the same loan account field. It labels the source “document” (`材料`) and assigns it a confidence score of 0.95.

| What I checked | What came back |
| --- | --- |
| Value kept | `old-account` |
| Source note | `案件表!D2；材料值：new-account（材料）` (“Case sheet!D2; value from document: new-account”) |
| Conflicts counted | 1 |

I'd look at the source note first. With the original cell reference and the competing value, a reviewer can go back to both sources. When the spreadsheet already has a value and the two disagree, the merge keeps the spreadsheet value and flags the conflict. A score of 0.95 didn't change that outcome.

The test stops at the merge. It supplies the candidate and its score directly, so this run involved no OCR, workbook edits after the merge, or messages to Feishu. It shows that the merged result retains the conflict. I'd need to watch someone use the tool to know whether they'd actually go back and check.

## Run the same test

From the repository root at [the revision I tested](https://github.com/ZhangShixing0/feishu-legal-ai-workgroup/tree/5fe92d7153c17620eb92d8ef3bfd8bcf58ba3521), run

```sh
python -m unittest discover -s "案件材料提取填表工具/tests" -p "test_core.py" -k existing_excel_values_are_preserved_and_conflicts_flagged -v
```

One test ran and passed. You can inspect its inputs and assertions, then follow the branch that preserves the existing value. [Test case](https://github.com/ZhangShixing0/feishu-legal-ai-workgroup/blob/5fe92d7153c17620eb92d8ef3bfd8bcf58ba3521/案件材料提取填表工具/tests/test_core.py#L222-L246) · [Field merge logic](https://github.com/ZhangShixing0/feishu-legal-ai-workgroup/blob/5fe92d7153c17620eb92d8ef3bfd8bcf58ba3521/案件材料提取填表工具/xlsx_template.py#L220-L261)

[Back to my profile](../README.md)
