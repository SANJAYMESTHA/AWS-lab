import boto3

s3 = boto3.client('s3')

bucket_name = 'sanju-new-bucket-12345'
file_name = 'file.txt'
s3.upload_file(file_name, bucket_name, file_name)
print ("file uploaded successfully")