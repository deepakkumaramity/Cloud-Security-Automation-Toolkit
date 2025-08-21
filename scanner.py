# scanner.py - CLI for running cloud scans
import argparse
from modules.aws_s3_scan import scan_s3_buckets
from modules.azure_db_scan import scan_azure_db
from modules.gcp_security_scan import scan_gcp_resources

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Run cloud security scans')
    parser.add_argument('--scan-all', action='store_true', help='Run all scans')
    args = parser.parse_args()

    if args.scan_all:
        scan_s3_buckets()
        scan_azure_db()
        scan_gcp_resources()
        print('All scans completed!')
