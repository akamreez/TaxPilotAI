from fastapi import FastAPI
from services.order_service import fetch_orders
from services.tax_service import (
    calculate_state_revenue,
    detect_nexus_states
)
from services.workflow_service import run_tax_analysis_workflow
from models import Order
from repositories.report_repository import (
    get_reports,
    save_report
)


app = FastAPI()


@app.get("/analyze")
def analyze():

    return run_tax_analysis_workflow()

@app.post("/analyze")
def analyze_orders(
    orders : list[Order]
):
        formatted_orders = []

        for order in orders:

            formatted_orders.append(
            {
                "state": order.state,
                "amount": order.amount
            }
        )

        state_revenue = calculate_state_revenue(
        formatted_orders
    )

        nexus_states = detect_nexus_states(
        state_revenue
    )


        save_report(state_revenue,nexus_states)

        return {
        "state_revenue": state_revenue,
        "nexus_states": nexus_states
    }


@app.get("/reports")
def reports():

    return get_reports()