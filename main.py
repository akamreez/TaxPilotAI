from services.tax_service import (
    calculate_state_revenue,
    detect_nexus_states
)
from services.order_service import (fetch_orders,validate_orders)
from services.logger_service import logger


orders = fetch_orders()



if not validate_orders(orders):
    logger.error(
        "Order validation failed"
    )
    exit()



state_revenue = calculate_state_revenue(
    orders
)

nexus_states = detect_nexus_states(
    state_revenue
)

print(state_revenue)
print(nexus_states)