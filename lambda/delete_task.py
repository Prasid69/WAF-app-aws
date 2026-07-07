import json
import boto3

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("Tasks")


def handler(event, context):
    user_id = event["requestContext"]["authorizer"]["jwt"]["claims"]["sub"]
    task_id = event["pathParameters"]["taskId"]

    table.delete_item(Key={"userId": user_id, "taskId": task_id})

    return {
        "statusCode": 204,
        "headers": {"Content-Type": "application/json"},
        "body": "",
    }