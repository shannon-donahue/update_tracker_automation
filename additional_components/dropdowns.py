from formatting.colors import (DROP_DOWN_PURPLE, DROPDOWN_BLUE, DROPDOWN_GREEN, DROPDOWN_GREY, 
                                                  DROPDOWN_GREY_BLUE, DROPDOWN_LIME, DROPDOWN_ORANGE, DROPDOWN_RED, 
                                                  DROPDOWN_SALMON, DROPDOWN_TEAL, DROPDOWN_YELLOW, DROPDOWN_LIGHT_PURPLE, DROPDOWN_DARK_ORANGE)
ENGINEER = {
    "values": ["---", "Casey", "Alec", "Jacob", "Kent", "Shannon", "Doug", "Stephen", "Alex", "Will", "Ryan", "Dan"],
    "column_letter": "F",
    "phase_one": {
        'sheetId': 0,
        'startColumnIndex': 5,
        'startRowIndex': 6,
        'endColumnIndex': 6,
        'endRowIndex': 22
    },
    "phase_two": {
        'sheetId': 0,
        'startColumnIndex': 5,
        'startRowIndex': 24,
        'endColumnIndex': 6,
        'endRowIndex': 41
    },
    "phase_three": {
        'sheetId': 0,
        'startColumnIndex': 5,
        'startRowIndex': 43,
        'endColumnIndex': 6,
        'endRowIndex': 75
    },
    "colors":{
        "---": DROPDOWN_GREY, 
        "Casey": DROPDOWN_BLUE, 
        "Alec": DROPDOWN_GREEN, 
        "Jacob": DROPDOWN_ORANGE, 
        "Kent": DROP_DOWN_PURPLE, 
        "Shannon": DROPDOWN_YELLOW, 
        "Doug": DROPDOWN_GREY_BLUE, 
        "Stephen": DROPDOWN_TEAL, 
        "Alex": DROPDOWN_LIME, 
        "Will": DROPDOWN_RED,
        "Ryan": DROPDOWN_LIGHT_PURPLE,
        "Dan": DROPDOWN_DARK_ORANGE,
    }
}

QE = {
    "values": ["---", "Will", "Alex"],
    "column_letter": "G",
    "phase_one": {
        'sheetId': 0,
        'startColumnIndex': 6,
        'startRowIndex': 6,
        'endColumnIndex': 7,
        'endRowIndex': 22
    },
    "phase_two": {
        'sheetId': 0,
        'startRowIndex': 24,
        'endRowIndex': 41,
        'startColumnIndex': 6,
        'endColumnIndex': 7
    },
    "phase_three": {
        'sheetId': 0,
        'startColumnIndex': 6,
        'startRowIndex': 43,
        'endColumnIndex': 7,
        'endRowIndex': 75
    },
    "colors": {
        "---": DROPDOWN_GREY,
        "Will": DROPDOWN_RED,
        "Alex": DROPDOWN_LIME
    }
}

FORKED = {
    "values": ["Yes", "No"],
    "column_letter": "H",
    "phase_one": {
        'sheetId': 0,
        'startColumnIndex': 7,
        'startRowIndex': 6,
        'endColumnIndex': 8,
        'endRowIndex': 22,
    },
    "phase_two": {
        'sheetId': 0,
        'startColumnIndex': 7,
        'startRowIndex': 24,
        'endColumnIndex': 8,
        'endRowIndex': 41
    },
    "phase_three": {
        'sheetId': 0,
        'startColumnIndex': 7,
        'startRowIndex': 43,
        'endColumnIndex': 8,
        'endRowIndex': 75
    },
    "colors": {
        "yes": DROPDOWN_SALMON,
        "no": DROPDOWN_GREY
    }
}

SC_UPDATED = {
    "values": ["Yes", "No", "---"],
    "column_letter": "I",
    "phase_one": {
        'sheetId': 0,
        'startColumnIndex': 8,
        'startRowIndex': 6,
        'endColumnIndex': 9,
        'endRowIndex': 22,
    },
    "phase_two": {
        'sheetId': 0,
        'startColumnIndex': 8,
        'startRowIndex': 24,
        'endColumnIndex': 9,
        'endRowIndex': 41
    },
    "phase_three": {
        'sheetId': 0,
        'startColumnIndex': 8,
        'startRowIndex': 43,
        'endColumnIndex': 9,
        'endRowIndex': 75
    }, 
    "colors": {
        "Yes": DROPDOWN_GREEN,
        "No": DROPDOWN_YELLOW, 
        "---": DROPDOWN_GREY
    }
}

DEPLOYED = {
    "values": ["Not Started", "In Progress", "Troubleshooting", "Done", "---"],
    "column_letter": ["M", "N", "R"],
    "phase_one": {
        'sheetId': 0,
        'startColumnIndex': [12,13, 17],
        'startRowIndex': 6,
        'endColumnIndex': [13, 14,18],
        'endRowIndex': 22
    },
    "phase_two": {
        'sheetId': 0,
        'startColumnIndex': [12,13, 17],
        'startRowIndex': 24,
        'endColumnIndex': [13, 14,18],
        'endRowIndex': 41
    },
    "phase_three": {
        'sheetId': 0,
        'startColumnIndex': [12,13, 17],
        'startRowIndex': 43,
        'endColumnIndex': [13, 14,18],
        'endRowIndex': 75
    },
    "colors": {
        "Not Started": DROPDOWN_SALMON, 
        "In Progress": DROPDOWN_BLUE, 
        "Troubleshooting": DROPDOWN_YELLOW, 
        "Done": DROPDOWN_GREEN, 
        "---": DROPDOWN_GREY
    }
}

IQETESTED = {
    "values": ["N/A", "Yes", "No", "---"],
    "column_letter": "O",
    "phase_one": {
        'sheetId': 0,
        'startColumnIndex': 14,
        'startRowIndex': 6,
        'endColumnIndex': 15,
        'endRowIndex': 22
    },
    "phase_two": {
        'sheetId': 0,
        'startColumnIndex': 14,
        'startRowIndex': 24,
        'endColumnIndex': 15,
        'endRowIndex': 41
    },
    "phase_three": {
        'sheetId': 0,
        'startColumnIndex': 14,
        'startRowIndex': 43,
        'endColumnIndex': 15,
        'endRowIndex': 75
    }, 
    "colors": {
        "N/A": DROPDOWN_GREY_BLUE, 
        "Yes": DROPDOWN_GREEN,
        "No": DROPDOWN_YELLOW, 
        "---": DROPDOWN_GREY
    }
}

UITESTED = {
    "values": ["N/A", "Not Started", "In Progress", "Troubleshooting", "Done", "---"],
    "column_letter": ["P", "S"],
    "phase_one": {
        'sheetId': 0,
        'startColumnIndex': [15, 18],
        'startRowIndex': 6,
        'endColumnIndex': [16, 19],
        'endRowIndex': 22
    },
    "phase_two": {
        'sheetId': 0,
        'startColumnIndex': [15, 18],
        'startRowIndex': 24,
        'endColumnIndex': [16, 19],
        'endRowIndex': 41
    },
    "phase_three": {
        'sheetId': 0,
        'startColumnIndex': [15, 18],
        'startRowIndex': 43,
        'endColumnIndex': [16, 19],
        'endRowIndex': 75
    },
    "colors": {
        "N/A": DROPDOWN_GREY_BLUE, 
        "Not Started": DROPDOWN_SALMON, 
        "In Progress": DROPDOWN_BLUE, 
        "Troubleshooting": DROPDOWN_YELLOW, 
        "Done": DROPDOWN_GREEN, 
        "---": DROPDOWN_GREY
    }
}

CCB = {
    "values": ["Awaiting CCB Approval", "Approved | SC Branch Needs Updating", "Done"],
    "column_letter": "Q",
    "phase_one": {
        'sheetId': 0,
        'startColumnIndex': 16,
        'startRowIndex': 6,
        'endColumnIndex': 17,
        'endRowIndex': 22
    },
    "phase_two": {
        'sheetId': 0,
        'startColumnIndex': 16,
        'startRowIndex': 24,
        'endColumnIndex': 17,
        'endRowIndex': 41
    },
    "phase_three": {
        'sheetId': 0,
        'startColumnIndex': 16,
        'startRowIndex': 43,
        'endColumnIndex': 17,
        'endRowIndex': 75
    },
    "colors": {
        "Awaiting CCB Approval": DROPDOWN_YELLOW, 
        "Approved | SC Branch Needs Updating": DROPDOWN_BLUE, 
        "Done": DROPDOWN_GREEN
    }
}

CONFIGUPDATED = {
    "values": ["N/A", "Not Started", "In Progress", "Troubleshooting", "Done", "---"],
    "column_letter": "L",
    "phase_one": {
        'sheetId': 0,
        'startColumnIndex': 12,
        'startRowIndex': 6,
        'endColumnIndex': 13,
        'endRowIndex': 22
    },
    "phase_two": {
        'sheetId': 0,
        'startColumnIndex': 12,
        'startRowIndex': 24,
        'endColumnIndex': 13,
        'endRowIndex': 41
    },
    "phase_three": {
        'sheetId': 0,
        'startColumnIndex': 12,
        'startRowIndex': 43,
        'endColumnIndex': 13,
        'endRowIndex': 75
    },
    "colors": {
        "N/A": DROPDOWN_GREY_BLUE, 
        "Not Started": DROPDOWN_SALMON, 
        "In Progress": DROPDOWN_BLUE, 
        "Troubleshooting": DROPDOWN_YELLOW, 
        "Done": DROPDOWN_GREEN, 
        "---": DROPDOWN_GREY
    }
}