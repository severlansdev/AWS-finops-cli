import boto3
import logging

logger = logging.getLogger(__name__)

class EIPAuditor:
    def __init__(self, region: str = "us-east-1"):
        self.ec2 = boto3.client('ec2', region_name=region)
        # EIPs not attached to a running instance cost ~$0.005/hr (~$3.60/month)
        self.COST_PER_MONTH = 3.60

    def get_unassociated_eips(self) -> list:
        """Finds all Elastic IPs that are not associated with an instance or NAT gateway."""
        try:
            addresses = self.ec2.describe_addresses()
            
            wasted_resources = []
            for eip in addresses.get('Addresses', []):
                if 'AssociationId' not in eip:
                    wasted_resources.append({
                        "id": eip.get('AllocationId', 'N/A'),
                        "ip": eip['PublicIp'],
                        "monthly_cost": self.COST_PER_MONTH
                    })
            return wasted_resources
        except Exception as e:
            logger.error(f"Error fetching Elastic IPs: {str(e)}")
            return []
