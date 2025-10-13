#!/usr/bin/env python3
import os

import aws_cdk as cdk

from infra.grocy.stack import GrocyStack


app = cdk.App()

GrocyStack(
    app, 
    "GrocyStack",
    env=cdk.Environment(account=os.getenv('CDK_DEFAULT_ACCOUNT'), region=os.getenv('CDK_DEFAULT_REGION')),
)

app.synth()
