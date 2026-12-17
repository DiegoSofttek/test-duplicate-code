from database import get_connection
from logger import log_activity
from report_processing import generate_report_summary


def get_connection():
    print("Conectando a la base de datos principal...")
    return {"status": "connected", "db_name": "finanzas_prod"}


def generate_expenses_report():
    log_activity("ReportExpenses", "Iniciando generación de reporte de gastos")
    conn = get_connection()
    summary = generate_report_summary(
        conn, "SELECT * FROM expenses WHERE month = 'current'"
    )
    log_activity("ReportExpenses", "Reporte finalizado exitosamente")

    return summary
