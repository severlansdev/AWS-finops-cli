import boto3
import logging

logger = logging.getLogger(__name__)

class EBSAuditor:
    def __init__(self, region: str = "us-east-1"):
        self.ec2 = boto3.client('ec2', region_name=region)
        # Average cost is roughly $0.08 per GB per month for gp3
        self.COST_PER_GB_MONTH = 0.08 

    def get_unattached_volumes(self) -> list:
        """Finds all EBS volumes that are not attached to any EC2 instance."""
        try:
            volumes = self.ec2.describe_volumes(
                Filters=[{'Name': 'status', 'Values': ['available']}]
            )
            
            wasted_resources = []
            for vol in volumes.get('Volumes', []):
                size = vol['Size']
                cost = size * self.COST_PER_GB_MONTH
                wasted_resources.append({
                    "id": vol['VolumeId'],
                    "type": vol['VolumeType'],
                    "size_gb": size,
                    "monthly_cost": round(cost, 2)
                })
            return wasted_resources
        except Exception as e:
            logger.error(f"Error fetching EBS volumes: {str(e)}")
            return []
