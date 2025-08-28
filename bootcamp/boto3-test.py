import boto3

s3 = boto3.resource('s3')

# get all available buckets
for bucket in s3.buckets.all():
    print(bucket.name)

my_bucket = s3.Bucket('capfresh-data-raw-bootcamp-team-1')

for my_bucket_object in my_bucket.objects.all():
    print(my_bucket_object.key)