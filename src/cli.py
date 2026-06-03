import click
from rich.console import Console
from auditor.ebs_auditor import EBSAuditor
from auditor.eip_auditor import EIPAuditor
from reporter import FinOpsReporter

console = Console()

@click.group()
def cli():
    """🌩️ AWS FinOps CLI: Find wasted cloud resources and save money."""
    pass

@cli.command()
@click.option('--region', default='us-east-1', help='AWS Region to scan')
def audit(region):
    """Scan AWS account for unattached EBS volumes and unassociated EIPs."""
    console.print(f"[bold blue]🔍 Scanning AWS Region: {region}...[/bold blue]\n")
    
    ebs_auditor = EBSAuditor(region=region)
    eip_auditor = EIPAuditor(region=region)
    
    with console.status("[bold yellow]Auditing EBS Volumes..."):
        ebs_wasted = ebs_auditor.get_unattached_volumes()
        
    with console.status("[bold yellow]Auditing Elastic IPs..."):
        eip_wasted = eip_auditor.get_unassociated_eips()

    if not ebs_wasted and not eip_wasted:
        console.print("[bold green]✅ No wasted resources found! Your environment is highly optimized.[/bold green]")
        return

    FinOpsReporter.generate_report(ebs_wasted, eip_wasted)

if __name__ == '__main__':
    cli()
