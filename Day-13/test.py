import boto3

client =boto3.client('s3')

response = client.get_bucket_acl(
     Bucket="nandeesh-6361709053"
)
print(response)