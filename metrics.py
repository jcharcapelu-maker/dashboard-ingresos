import pandas as pd

REGIONS = ["Europa", "Norteamérica", "Asia", "Latinoamérica"]

class KPI:
    def __init__(self, revenue, revenue_delta, orders, orders_delta, aov, aov_delta):
        self.revenue = revenue
        self.revenue_delta = revenue_delta
        self.orders = orders
        self.orders_delta = orders_delta
        self.aov = aov
        self.aov_delta = aov_delta

def kpis(region, quarter):
    if region == "Europa" and quarter == "Q3":
        return KPI(
            revenue="4,11 millones de euros",
            revenue_delta="-13.8%",
            orders="18.4k",
            orders_delta="2.2%",
            aov="223 €",
            aov_delta="-15,7%",
        )
    return KPI(
        revenue="3,50 millones de euros",
        revenue_delta="5.4%",
        orders="15.2k",
        orders_delta="-1.1%",
        aov="230 €",
        aov_delta="6.5%",
    )

def by_month(region):
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    revenues = [1.42, 1.38, 1.51, 1.56, 1.62, 1.59, 1.40, 1.33, 1.37, 1.46, 1.52, 1.61]
    return pd.DataFrame({"month": months, "revenue": revenues})
