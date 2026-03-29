import boto3

s3 = boto3.client('s3')

bucket_name = 'sanju-new-bucket-12345'
file_name = 'file.txt'

s3.download_file(bucket_name, file_name, 'downloaded_file.txt')
print("file downloaded successfully")