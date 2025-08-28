import boto3
import pandas as pd
import io

def clean_and_upload_s3_data(
    bucket_name,
    input_file_key,
    region="us-east-1"
):
    """
    Downloads a CSV file from S3, cleans it (example operations), 
    and uploads the cleaned data back to S3.
    """

    s3_client = boto3.client("s3", region_name=region)

    try:
        # 1. Download the S3 object (file) into memory
        response = s3_client.get_object(Bucket=bucket_name, Key=input_file_key)
        data = response["Body"].read().decode("utf-8")
        df = pd.read_csv(io.StringIO(data))

        print(f"Original DataFrame head:\n{df.head()}")
        print(f"Original DataFrame info:\n{df.info()}")
    except Exception as e:
        print(f"Error occurred: {e}")

       # Example usage
clean_and_upload_s3_data(
    "capfresh-data-raw-bootcamp-team-1",
    "locations.csv",
)