import pygsheets

# Authorize
gc = pygsheets.authorize(service_file="market-search-2023-48a880c79a7c.json")

# Open sheet
sh = gc.open("testing")
wks = sh[0]

requests = [
    {
    "addConditionalFormatRule": {
        "rule": {
            "ranges": [{
                "sheetId": wks.id,
                "startRowIndex": 0,
                "endRowIndex": 1000,
                "startColumnIndex": 0,
                "endColumnIndex": 1
            }],
            "booleanRule": {
                "condition": {
                    "type": "NUMBER_GREATER_THAN_EQ",
                    "values": [{"userEnteredValue": "=A$27+0.05"}]
                },
                "format": {
                    "backgroundColor": {"red": 0, "green": 1, "blue": 0.8} # light green
                }
            }
        },
        "index": 0
    }
},
    {
    "addConditionalFormatRule": {
        "rule": {
            "ranges": [{
                "sheetId": wks.id,
                "startRowIndex": 0,
                "endRowIndex": 1000,
                "startColumnIndex": 0,
                "endColumnIndex": 1
            }],
            "booleanRule": {
                "condition": {
                    "type": "NUMBER_GREATER_THAN_EQ",
                    "values": [{"userEnteredValue": "=A$27+0.1"}]
                },
                "format": {
                    "backgroundColor": {"red": 0, "green": 0.8, "blue": 1} # light blue
                }
            }
        },
        "index": 0
    }
},
    {
    "addConditionalFormatRule": {
        "rule": {
            "ranges": [{
                "sheetId": wks.id,
                "startRowIndex": 0,
                "endRowIndex": 1000,
                "startColumnIndex": 0,
                "endColumnIndex": 1
            }],
            "booleanRule": {
                "condition": {
                    "type": "NUMBER_LESS_THAN_EQ",
                    "values": [{"userEnteredValue": "=A$27-0.05"}]
                },
                "format": {
                    "backgroundColor": {"red": 1, "green": 0.75, "blue": 0.55} # light orange
                }
            }
        },
        "index": 0
    }
},
    {
    "addConditionalFormatRule": {
        "rule": {
            "ranges": [{
                "sheetId": wks.id,
                "startRowIndex": 0,
                "endRowIndex": 1000,
                "startColumnIndex": 0,
                "endColumnIndex": 1
            }],
            "booleanRule": {
                "condition": {
                    "type": "NUMBER_LESS_THAN_EQ",
                    "values": [{"userEnteredValue": "=A$27-0.1"}]
                },
                "format": {
                    "backgroundColor": {"red": 1, "green": 0, "blue": 0} # red
                }
            }
        },
        "index": 0
    }
},
    {
    "addConditionalFormatRule": {
        "rule": {
            "ranges": [{
                "sheetId": wks.id,
                "startRowIndex": 0,
                "endRowIndex": 100,
                "startColumnIndex": 0,
                "endColumnIndex": 1
            }],
            "booleanRule": {
                "condition": {
                    "type": "CUSTOM_FORMULA",
                    "values": [{"userEnteredValue": "=AND(A1 > A$27-0.05, A1 < A$27+0.05)"}]
                },
                "format": {
                    "backgroundColor": {"red": 1, "green": 1, "blue": 1} # white
                }
            }
        },
        "index": 0
    }
}
]

# ✅ Correct call
wks.client.sheet.batch_update(sh.id, requests)
