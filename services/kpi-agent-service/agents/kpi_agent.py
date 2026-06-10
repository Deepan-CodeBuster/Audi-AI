from services.sql_client import SQLClient

class KPIAgent:

    async def run(self, question):

        question = question.lower()

        if "completion rate" in question:
            return self.audit_completion_rate()

        if "average audit score" in question:
            return self.average_audit_score()

        if "critical findings" in question:
            return self.critical_findings_percentage()

        return {
            "error": "Unsupported KPI"
        }
    
    def audit_completion_rate(self):

        completed = SQLClient.ask(
            "How many audits are completed?"
        )

        total = SQLClient.ask(
            "How many audits exist?"
        )

        completed_count = (
            completed["result"][0]["count"]
        )

        total_count = (
            total["result"][0]["count"]
        )

        percentage = round(
            (completed_count / total_count) * 100,
            2
        )

        return {
            "kpi": "audit_completion_rate",
            "value": percentage
        }
    
    def average_audit_score(self):

        result = SQLClient.ask(
            "What is the average audit score?"
        )

        return {
            "kpi": "average_audit_score",
            "value": result["result"][0]["avg"]
        }
    
    def critical_findings_percentage(self):

        critical = SQLClient.ask(
            "How many critical findings?"
        )

        total = SQLClient.ask(
            "How many findings exist?"
        )

        critical_count = (
            critical["result"][0]["count"]
        )

        total_count = (
            total["result"][0]["count"]
        )

        percentage = round(
            (critical_count / total_count) * 100,
            2
        )

        return {
            "kpi": "critical_findings_percentage",
            "value": percentage
        }
    