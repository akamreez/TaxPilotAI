from services.logger_service import logger


def calculate_state_revenue(orders):
    
    state_revenue = {}
    logger.info("Calculating state revenue")
    
    for order in orders:
        state = order["state"]
        amount = order["amount"]

        state_revenue[state] = (
            state_revenue.get(state, 0)
            + amount
        )

    logger.info(
    f"Revenue calculated: {state_revenue}"
)
    
    return state_revenue

def detect_nexus_states(state_revenue):
    nexus_states = []
    logger.info("Detecting nexus states")

    for state, revenue in state_revenue.items():

        if revenue > 100000:
            nexus_states.append(state)

    logger.info(
    f"Nexus detected in {state}"
)
    
    return nexus_states