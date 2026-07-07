import json
import uuid
import datetime
import boto3

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("Tasks")


def handler(event, context):
    # The userId comes from the Cognito JWT claims injected by API Gateway
    user_id = event["requestContext"]["authorizer"]["jwt"]["claims"]["sub"]
    body = json.loads(event["body"])

    task = {
        "userId": user_id,
        "taskId": str(uuid.uuid4()),
        "title": body["title"],
        "completed": False,
        "createdAt": datetime.datetime.utcnow().isoformat(),
    }

    table.put_item(Item=task)

    return {
        "statusCode": 201,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(task),
    }