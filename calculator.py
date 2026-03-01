from dataclasses import dataclass


@dataclass
class CalculationResult:
    estimated_savings_per_month: int
    estimated_roi_months: int
    estimated_yearly_savings: int


def _get_savings_coef(equipment_info: str) -> float:
    text = equipment_info.lower()

    if "bitmain" in text or "s19" in text:
        return 0.20
    if "whatsminer" in text or "m30" in text or "m50" in text:
        return 0.22

    return 0.15


def calculate_economics(
    current_monthly_cost: int,
    equipment_info: str,
    base_project_cost: int | None = None,
) -> CalculationResult:
    if current_monthly_cost <= 0:
        raise ValueError("current_monthly_cost должен быть > 0")

    coef = _get_savings_coef(equipment_info)
    estimated_savings_per_month = int(current_monthly_cost * coef)
    estimated_yearly_savings = estimated_savings_per_month * 12

    if base_project_cost is None:
        base_project_cost = estimated_savings_per_month * 10

    estimated_roi_months = int(round(base_project_cost / estimated_savings_per_month))

    return CalculationResult(
        estimated_savings_per_month=estimated_savings_per_month,
        estimated_roi_months=estimated_roi_months,
        estimated_yearly_savings=estimated_yearly_savings,
    )
