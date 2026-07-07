import json
import boto3

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("Tasks")


def handler(event, context):
    user_id = event["requestContext"]["authorizer"]["jwt"]["claims"]["sub"]
    task_id = event["pathParameters"]["taskId"]
    body = json.loads(event["body"])

    # Only allow updating title and completed status
    update_expression = "SET title = :title, completed = :completed"
    expression_values = {
        ":title": body.get("title"),
        ":completed": body.get("completed", False),
    }

    response = table.update_item(
        Key={"userId": user_id, "taskId": task_id},
        UpdateExpression=update_expression,
        ExpressionAttributeValues=expression_values,
        ReturnValues="ALL_NEW",
    )

    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(response["Attributes"]),
    }