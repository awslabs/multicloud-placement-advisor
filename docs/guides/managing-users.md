# Managing Users and Roles

This guide explains how the Multicloud Placement Advisor controls who can use it, and how to give people access and let some of them change the scoring model. It assumes you have never managed users in AWS before.

The first part explains how sign-in works. The second part, [Instructions](#instructions), walks through each task. For each task it links to the official AWS documentation and tells you exactly what to enter for this app.

---

## Words used in this guide

- **Amazon Cognito** — the AWS service that handles sign-in for the app.
- **User pool** — the list of people who can sign in to one deployment. Each deployment has exactly one.
- **Group** — a named set of users inside a user pool. The app uses one group, **`model-admins`**.
- **Role** — what a user is allowed to do in the app. There are two: **user** and **model administrator**.
- **Stack** — the set of AWS resources one deployment creates, managed by AWS CloudFormation. Its name is `<prefix>-dev`, for example `mcp-agent-dev`.
- **Prefix** — the name you gave the deployment, the second argument to the deploy script. In `python3 scripts/deploy.py dev mcp-agent us-east-1`, the prefix is `mcp-agent`.

---

## How the app uses Cognito

### What it is used for

Cognito decides who can open the app. When sign-in is on:

- **Only people you add can sign in.** Nobody can sign themselves up.
- **People sign in with their email address** and a password they choose. The password must be at least 10 characters and include an upper-case letter, a lower-case letter, a number and a symbol.
- **Membership of the `model-admins` group** decides who can save changes to the scoring model.

### How it works

1. When someone opens the app, it sends them to a Cognito sign-in page. After they sign in, Cognito sends them back to the app.
2. Every request the app makes from then on carries a sign-in token from Cognito. AWS checks the token before the request reaches the app, so nobody can use the app without signing in.
3. The token also lists the groups the person is in. When someone saves on the **Configure Model** page, the app checks for `model-admins` and refuses the save if it is missing.
4. The app records who started each analysis, and returns the results only to that person.

### The two roles

| Role | How someone gets it | What they can do |
|---|---|---|
| **User** | You add them to the user pool | Sign in; run assessments; use Review & Adjust, the results and the chat; save and load scenarios; download the PDF audit report; open **Configure Model** and look at the configuration |
| **Model administrator** | A user you also add to the `model-admins` group | Everything a user can do, plus **save** changes on the **Configure Model** page |

A few things to know:

- **Signing in never makes someone an administrator.** You add them to `model-admins` as a separate step.
- **A user who is not an administrator can still edit the Configure Model page,** but when they save, the app refuses with "Model administrator access required" and nothing changes.
- **Each user sees only their own analyses,** and that includes administrators. Saved scenarios are files on the user's own computer, so they are shared only if the user shares the file.
- **A configuration change affects everyone.** When an administrator saves, every user's next analysis uses the new configuration. [Configuring the Scoring Model](./model-configuration.md) explains what each setting does.

### Is sign-in turned on for your deployment?

Sign-in is **on by default**. A normal deployment creates the user pool and the `model-admins` group for you. See [Secure default (US)](./deployment.md#secure-default-us) in the Deployment guide.

It is off only if whoever deployed the app chose `--allow-unauthenticated-public-access` and confirmed it, by typing the acknowledgement or with the CI acknowledgement flag. Then there are no users and no roles, anyone with the web address can use the app, and nobody can save changes on the **Configure Model** page. See [Explicit unauthenticated public access](./deployment.md#explicit-unauthenticated-public-access). Running the app on your own computer has no sign-in either; see [Run locally](./deployment.md#run-locally).

To check, use either of these:

- **Open the app.** If it sends you to a sign-in page, and there is a **Logout** button in the top navigation once you are in, sign-in is on.
- **Look at the stack.** In the [CloudFormation console](https://console.aws.amazon.com/cloudformation/home), switch to the deployment's region, open the stack, and choose the **Outputs** tab. **AuthenticationMode** says `Cognito JWT authentication required` when sign-in is on and `UNAUTHENTICATED PUBLIC ACCESS` when it is off.

The rest of this guide applies only when sign-in is on.

---

## Instructions

You need access to the AWS account the app is deployed in, with permission to manage Cognito users. The AWS documentation linked below shows each task in the **AWS Console** (the web interface). The same pages link to the command-line equivalents, and the [appendix](#appendix-the-same-tasks-in-the-aws-cli) lists them for this app.

### The details you will need

These values are specific to your deployment. Everything else on the AWS forms can be left as it is.

| You need | What it is | How to find it |
|---|---|---|
| **Region** | Where the app is deployed | The third argument to the deploy script, for example `us-east-1`. Each region has its own user pool, so a user added in `eu-west-1` cannot sign in to a deployment in `us-east-1`. Select this region in the top right of the AWS Console before you start. |
| **User pool** | The pool for your deployment | In the [Cognito console](https://console.aws.amazon.com/cognito/home), choose **User pools**. Yours is named `<prefix>-users-dev`, for example `mcp-agent-users-dev`. Its ID, such as `us-east-1_AbC123xyz`, is the **CognitoUserPoolId** value on the stack's **Outputs** tab (see [Is sign-in turned on](#is-sign-in-turned-on-for-your-deployment)). |
| **Username** | Who you are adding | The person's email address. Enter it wherever AWS asks for the username: the app signs people in by email. In lists, Cognito shows a generated ID as the **User name** and the email address in its own column. |
| **Group** | The administrator group | Always `model-admins`. The deployment creates it; do not create another. |

### Add a user

**The first user** can be added by the deploy script: deploy with `--user-email` and it adds that person for you. See [Authentication and administrator authorisation](./deployment.md#authentication-and-administrator-authorisation). They are a user, not an administrator, until you add them to `model-admins`.

**Everyone else:** follow **Create a user** in the AWS guide [Creating user accounts as administrator](https://docs.aws.amazon.com/cognito/latest/developerguide/how-to-create-user-accounts.html#creating-a-new-user-using-the-users-tab), in your user pool. When the form asks, enter:

| Field | What to enter |
|---|---|
| **Invitation message** | Choose **email**. This emails the person their temporary password. Do not choose SMS: the deployment does not set up text messages. |
| **Email address** (the username) | The person's email address. |
| **Email verified** | Mark the email address as verified. The deploy script does the same. |
| **Password** | **Generate a password**, so Cognito creates a temporary one and puts it in the invitation. |
| Phone number, other attributes | Leave blank. The app does not use them. |

You do not need to set up an email sender first. The AWS guide mentions configuring one, but the deployment uses Cognito's own email sender, which the deploy script's invitations already use. Cognito's own sender has a low daily sending limit, so if you invite many people at once, some invitations may not arrive (see [Email settings](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-email.html)).

**What the new user does:**

1. They receive an email from `no-reply@verificationemail.com` with a **temporary password**. It is valid for 7 days, the Cognito default. If it does not arrive, ask them to check their spam folder.
2. They open the app's web address and sign in with their email address and the temporary password.
3. Cognito asks them to choose their own password.

If they later forget their password, they choose **Forgot your password?** on the sign-in page, and Cognito emails them a code.

If the invitation is lost or the temporary password has expired, send a new one with the CLI command in the [appendix](#appendix-the-same-tasks-in-the-aws-cli), or delete the user and add them again.

### Make a user a model administrator

In your user pool, choose **Users**, then the person's email address. Under **Group memberships**, add them to **`model-admins`**. This is the last step of [Create a user](https://docs.aws.amazon.com/cognito/latest/developerguide/how-to-create-user-accounts.html#creating-a-new-user-using-the-users-tab) in the AWS guide. For more on groups, see [Adding groups to a user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-user-groups.html).

| Field | What to enter |
|---|---|
| **Group** | `model-admins` |

The change applies when their sign-in is next renewed, within about an hour. To apply it at once, they click **Logout** and sign in again. Give this role only to people who should change the scoring for everyone.

### Check who has which role

In your user pool:

- **Users** lists everyone who can sign in. A status of `FORCE_CHANGE_PASSWORD` means the person has not signed in yet; `CONFIRMED` means they have. See [Managing and searching for user accounts](https://docs.aws.amazon.com/cognito/latest/developerguide/how-to-manage-user-accounts.html).
- **Groups**, then **`model-admins`**, lists the model administrators.

### Remove access

| To | Do this | AWS documentation |
|---|---|---|
| Take away administrator rights, but keep the login | Open the user and remove them from `model-admins` under **Group memberships**. Applies when their sign-in is next renewed, within about an hour. | [Create a user](https://docs.aws.amazon.com/cognito/latest/developerguide/how-to-create-user-accounts.html#creating-a-new-user-using-the-users-tab) (last step) |
| Stop someone signing in, with the option to let them back later | **Disable user access** on the user. **Enable user access** lets them back in. | [Enable, disable, and delete user accounts](https://docs.aws.amazon.com/cognito/latest/developerguide/how-to-manage-user-accounts.html#manage-user-accounts-enable-disable) |
| Remove someone completely | **Delete** the user. This cannot be undone; to let them back, add them again. | [Enable, disable, and delete user accounts](https://docs.aws.amazon.com/cognito/latest/developerguide/how-to-manage-user-accounts.html#manage-user-accounts-enable-disable) |

Someone already signed in when you disable or delete them cannot sign in again, but the app keeps accepting the sign-in token they already hold until it expires, within about an hour.

---

## Good to know

- **Removing the deployment removes its users.** The cleanup script deletes the user pool, its users and the `model-admins` group. See [Cleanup](./deployment.md#cleanup).
- **Moving to another region means adding users again,** because the new region has its own user pool. See [Regional migration](./deployment.md#regional-migration).
- **Extra security settings** such as multi-factor authentication, or signing in through your organisation's identity provider, are not set up by the deployment. Add them in Cognito to meet your organisation's policy.

---

## Appendix: the same tasks in the AWS CLI

If you prefer the command line, set your deployment's details once, then run the command for the task. The Deployment guide's [Prerequisites](./deployment.md#before-you-start) cover setting up the CLI. If you open a new terminal, set the details again.

```bash
# Your deployment's details
STACK_NAME=mcp-agent-dev
REGION=us-east-1
EMAIL=new.user@example.com
USER_POOL_ID=$(aws cloudformation describe-stacks \
  --stack-name "$STACK_NAME" --region "$REGION" \
  --query 'Stacks[0].Outputs[?OutputKey==`CognitoUserPoolId`].OutputValue' \
  --output text)

# Add a user (the same command the deploy script uses)
aws cognito-idp admin-create-user --user-pool-id "$USER_POOL_ID" --username "$EMAIL" \
  --user-attributes Name=email,Value="$EMAIL" Name=email_verified,Value=true \
  --desired-delivery-mediums EMAIL --region "$REGION"

# Send a new invitation (only for a user who has not chosen their own password yet)
aws cognito-idp admin-create-user --user-pool-id "$USER_POOL_ID" --username "$EMAIL" \
  --message-action RESEND --desired-delivery-mediums EMAIL --region "$REGION"

# Make a user a model administrator, or take it away
aws cognito-idp admin-add-user-to-group --user-pool-id "$USER_POOL_ID" --username "$EMAIL" \
  --group-name model-admins --region "$REGION"
aws cognito-idp admin-remove-user-from-group --user-pool-id "$USER_POOL_ID" --username "$EMAIL" \
  --group-name model-admins --region "$REGION"

# See who can sign in, and who is an administrator
aws cognito-idp list-users --user-pool-id "$USER_POOL_ID" --region "$REGION" \
  --query "Users[].[Attributes[?Name=='email']|[0].Value,UserStatus,Enabled]" --output table
aws cognito-idp list-users-in-group --user-pool-id "$USER_POOL_ID" --group-name model-admins \
  --region "$REGION" --query "Users[].Attributes[?Name=='email'][] | [].Value" --output table

# Disable, enable or delete a user
aws cognito-idp admin-disable-user --user-pool-id "$USER_POOL_ID" --username "$EMAIL" --region "$REGION"
aws cognito-idp admin-enable-user  --user-pool-id "$USER_POOL_ID" --username "$EMAIL" --region "$REGION"
aws cognito-idp admin-delete-user  --user-pool-id "$USER_POOL_ID" --username "$EMAIL" --region "$REGION"
```

If `USER_POOL_ID` comes back empty or `None`, check the stack name and region, and check that sign-in is on.

---

## Related documentation

- [Deployment and Operations Guide](./deployment.md) — deploying, sign-in settings and cleanup
- [Configuring the Scoring Model](./model-configuration.md) — what a model administrator can change
- [User Guide](./user-guide.md) — the assessment journey every user follows
