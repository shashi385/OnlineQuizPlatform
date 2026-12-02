
import os
import json
import logging
import gspread

logger = logging.getLogger(__name__)

def send_result_to_google_sheet(attempt):
    try:
        credentials_info = json.loads(
            os.environ["GOOGLE_SERVICE_ACCOUNT_JSON"]
        )

        spreadsheet_id = os.environ["GOOGLE_SHEET_ID"]

        client = gspread.service_account_from_dict(
            credentials_info
        )

        spreadsheet = client.open_by_key(spreadsheet_id)
        sheet = spreadsheet.sheet1

        percentage = (
            round(
                (attempt.score / attempt.total_questions) * 100,
                2
            )
            if attempt.total_questions else 0
        )

        row = [
            attempt.student.username,
            attempt.quiz.title,
            attempt.score,
            attempt.total_questions,
            percentage,
            attempt.completed_at.strftime("%Y-%m-%d %H:%M:%S")
            if attempt.completed_at else ""
        ]

        sheet.append_row(row)

    except Exception:
        logger.exception("Could not send quiz result to Google Sheets")