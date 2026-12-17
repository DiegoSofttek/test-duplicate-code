from database import get_connection
from logger import log_activity
from report_processing import generate_report_summary


def generate_sales_report():
    log_activity("ReportSales", "Iniciando generación de reporte de ventas")
    conn = get_connection()
    summary = generate_report_summary(
        conn, "SELECT * FROM sales WHERE month = 'current'"
    )
    log_activity("ReportSales", "Reporte finalizado exitosamente")

    return summary
