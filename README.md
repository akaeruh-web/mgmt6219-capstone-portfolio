# Client and Matter Insights | Data Analytics Capstone
**Henry Ehima Akaeru | Fanshawe College | MGMT-6219 | Fall 2026**

## About the project
This Group 1 Riipen capstone examined historical client and legal matter records for an Ontario law firm to support service improvement and operational planning. The original brief concerned customer feedback, but the available records did not include actual satisfaction ratings. The team therefore used descriptive analytics rather than predictive modeling or satisfaction scoring.

## My role
I was a member of Group 1. My primary contribution was developing business recommendations based on the analytical findings. I focused on improving client follow-up, service planning, data quality and operational decision-making. The dashboard, cleaned workbook, report and presentation were collective team deliverables.

## Key skills and tools
- Excel and ETL: standardizing dates, codes and locations, preserving identifiers and documenting quality issues. See [data preparation](documentation/data_preparation.md).
- Descriptive analytics: distinct counts, proportions and repeat-client analysis. See [aggregate data](data/aggregate_summary.csv).
- Power BI: KPI cards, slicers and visual reporting. See [project summary](documentation/project_summary.md).
- Data storytelling: interpreting findings and proposing evidence-based actions.
- Python: [supplementary KPI validation](code/kpi_validation.py), newly prepared for this portfolio, not original capstone code.

## Project highlights
- The team analyzed 2,285 unique clients and 3,372 distinct matters.
- 574 clients had multiple matters (25.1%); this suggests follow-up opportunities, not proof of satisfaction.
- The team documented data-quality issues and preserved legitimate repeated client IDs.
- The Power BI dashboard supported exploration by date, location, client type and law type.
- Recommendations included voluntary feedback collection and validation of dashboard measures.

## Client activity visual
![Aggregate client activity](dashboard/client_activity.png)

## How to navigate
| Folder | Contents |
|---|---|
| data | Aggregate client counts only |
| dashboard | Recreated aggregate chart, not the original Power BI file |
| documentation | Project summary and ETL notes |
| code | Supplementary Python example |

## Privacy and client note
The client name is omitted and no individual records, identifiers, contact details, case descriptions or original PBIX are included. Aggregate findings are derived from the team workbook and must still be approved for external disclosure by the client and college. Keep this repository private until permission is confirmed. No claim is made that the original data was anonymized or synthetic.

## Sources and credit
Group 1, MGMT-6219 (2026), final capstone report, final presentation and cleaned client workbook. Team deliverables are credited collectively. The portfolio chart, aggregate CSV and example Python script were prepared separately for this portfolio.
