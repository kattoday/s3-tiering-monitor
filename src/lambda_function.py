import boto3

def lambda_handler(event, context):
    print("✅ Lambda started — beginning S3 scan.")

    s3 = boto3.client('s3')
    bucket = 'kat2-bucket-test'

    try:
        # List objects in the bucket
        response = s3.list_objects_v2(Bucket=bucket)
        contents = response.get('Contents', [])

        if not contents:
            print("📭 No objects found in bucket.")
            return "Bucket is empty."

        # Loop through each object and log its storage class
        for obj in contents:
            key = obj['Key']
            storage_class = obj.get('StorageClass', 'STANDARD')
            print(f"📦 Object: {key} | Storage Class: {storage_class}")

        print("✅ Scan complete.")
        return "Scan complete."

    except Exception as e:
        print(f"❌ Error during scan: {str(e)}")
        return f"Failed: {str(e)}"
