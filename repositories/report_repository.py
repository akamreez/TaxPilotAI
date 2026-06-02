import json
#this entire file is to save the report data to the database and get reports of the data
from database import (
    connection,
    cursor
)

def save_report(
    state_revenue,
    nexus_states
):


    print("SAVE_REPORT CALLED")

    cursor.execute(
        """
        INSERT INTO reports
        (
            state_revenue,
            nexus_states
        )
        VALUES (?, ?)
        """,
        (
            json.dumps(state_revenue),
            json.dumps(nexus_states)
        )
    )

    connection.commit()
    print("REPORT SAVED")


def get_reports():

    cursor.execute(
        "SELECT * FROM reports"
    )

    rows = cursor.fetchall()
    

    print(rows)
    reports = []

    for row in rows:

        reports.append(
            {
                "id": row[0],
                "state_revenue": json.loads(
                    row[1]
                ),
                "nexus_states": json.loads(
                    row[2]
                )
            }
        )

    return reports