import boto3

s3 = boto3.client('s3')

bucket_name = 'sanju-new-bucket-12345'  
region = 'ap-south-1'

s3.create_bucket(
    Bucket = 'sanju-new-bucket-12345', 
    CreateBucketConfiguration={
        'LocationConstraint': region
        }
)
print("bucket created successfully")