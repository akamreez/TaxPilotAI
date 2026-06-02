from services.order_service import fetch_orders
from services.tax_service import calculate_state_revenue, detect_nexus_states
from repositories.report_repository import (
    save_report
)

def run_tax_analysis_workflow():
    orders = fetch_orders()

    state_revenue = calculate_state_revenue(
        orders
    )

    nexus_states = detect_nexus_states(
        state_revenue
    )

    save_report(
    state_revenue,
    nexus_states
) #instead of just returning the data, we save it to the database for future reference
    
    
    

    return {
        "state_revenue": state_revenue,
        "nexus_states": nexus_states
    }