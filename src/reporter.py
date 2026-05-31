from rich.console import Console
from rich.table import Table

console = Console()

class FinOpsReporter:
    @staticmethod
    def generate_report(ebs_wasted: list, eip_wasted: list):
        total_saved = 0.0

        # EBS Table
        if ebs_wasted:
            table = Table(title="📦 Unattached EBS Volumes (Wasted Money)")
            table.add_column("Volume ID", style="cyan")
            table.add_column("Type", style="magenta")
            table.add_column("Size (GB)", justify="right")
            table.add_column("Monthly Cost ($)", justify="right", style="red")

            for item in ebs_wasted:
                table.add_row(item['id'], item['type'], str(item['size_gb']), f"${item['monthly_cost']}")
                total_saved += item['monthly_cost']
            
            console.print(table)
            console.print("\n")

        # EIP Table
        if eip_wasted:
            table = Table(title="🌐 Unassociated Elastic IPs (Wasted Money)")
            table.add_column("Allocation ID", style="cyan")
            table.add_column("Public IP", style="magenta")
            table.add_column("Monthly Cost ($)", justify="right", style="red")

            for item in eip_wasted:
                table.add_row(item['id'], item['ip'], f"${item['monthly_cost']}")
                total_saved += item['monthly_cost']
            
            console.print(table)
            console.print("\n")

        # Summary
        console.print(f"[bold green]🎯 Total Estimated Monthly Savings: ${round(total_saved, 2)}[/bold green]")
        console.print("[dim]Action: Consider deleting these resources if they are no longer needed.[/dim]")
