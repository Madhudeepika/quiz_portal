from flask import Flask, render_template, request, session
from flask_cors import CORS
app = Flask(__name__)
CORS (app)
app.secret_key = "quiz_secret_key"








AWS_QUESTIONS = [
    {
        "question": "What does AWS stand for?",
        "options": [
            "Amazon Web Service",
            "Amazon Web Services",
            "Advanced Web Services",
            "Application Web Services"
        ],
        "answer": "Amazon Web Services",
        "explanation": "AWS is the cloud computing platform provided by Amazon Web Services."
    },
    {
        "question": "Which AWS service provides virtual servers in the cloud?",
        "options": [
            "S3",
            "EC2",
            "IAM",
            "Lambda"
        ],
        "answer": "EC2",
        "explanation": "Amazon EC2 provides scalable virtual machines called instances."
    },
    {
        "question": "Which AWS service is used for object storage?",
        "options": [
            "EC2",
            "VPC",
            "S3",
            "Route 53"
        ],
        "answer": "S3",
        "explanation": "Amazon S3 stores files, images, videos, backups, and other objects."
    },
    {
        "question": "What does EC2 stand for?",
        "options": [
            "Elastic Cloud Compute",
            "Elastic Compute Cloud",
            "Enterprise Cloud Computing",
            "Extended Cloud Computing"
        ],
        "answer": "Elastic Compute Cloud",
        "explanation": "Amazon EC2 provides resizable compute capacity in the cloud."
    },
    {
        "question": "Which AWS service is used to manage users and permissions?",
        "options": [
            "IAM",
            "S3",
            "RDS",
            "CloudFront"
        ],
        "answer": "IAM",
        "explanation": "AWS Identity and Access Management controls access to AWS resources."
    },
    {
        "question": "Which AWS service provides a managed relational database?",
        "options": [
            "DynamoDB",
            "S3",
            "RDS",
            "Lambda"
        ],
        "answer": "RDS",
        "explanation": "Amazon RDS manages databases such as MySQL, PostgreSQL, and SQL Server."
    },
    {
        "question": "Which AWS service is a NoSQL database?",
        "options": [
            "RDS",
            "DynamoDB",
            "Aurora",
            "Redshift"
        ],
        "answer": "DynamoDB",
        "explanation": "Amazon DynamoDB is a fully managed NoSQL database service."
    },
    {
        "question": "Which AWS service is used for serverless computing?",
        "options": [
            "EC2",
            "Lambda",
            "VPC",
            "EBS"
        ],
        "answer": "Lambda",
        "explanation": "AWS Lambda runs code without managing servers."
    },
    {
        "question": "Which AWS service is used for DNS management?",
        "options": [
            "Route 53",
            "CloudWatch",
            "EC2",
            "SNS"
        ],
        "answer": "Route 53",
        "explanation": "Amazon Route 53 provides domain registration and DNS routing."
    },
    {
        "question": "Which AWS service is used for monitoring AWS resources?",
        "options": [
            "CloudWatch",
            "IAM",
            "VPC",
            "EBS"
        ],
        "answer": "CloudWatch",
        "explanation": "Amazon CloudWatch collects metrics, logs, and events."
    },
    {
        "question": "What is an AWS Region?",
        "options": [
            "A virtual machine",
            "A physical data center location group",
            "A storage service",
            "A security service"
        ],
        "answer": "A physical data center location group",
        "explanation": "An AWS Region is a geographic area containing multiple Availability Zones."
    },
    {
        "question": "What is an Availability Zone?",
        "options": [
            "A DNS service",
            "A single data center or group of data centers within a Region",
            "A storage bucket",
            "A database service"
        ],
        "answer": "A single data center or group of data centers within a Region",
        "explanation": "Availability Zones provide high availability and fault tolerance."
    },
    {
        "question": "Which AWS storage service provides block storage for EC2 instances?",
        "options": [
            "S3",
            "Glacier",
            "EBS",
            "CloudFront"
        ],
        "answer": "EBS",
        "explanation": "Amazon EBS provides persistent block-level storage for EC2."
    },
    {
        "question": "Which AWS service is primarily used for content delivery?",
        "options": [
            "CloudFront",
            "Lambda",
            "VPC",
            "IAM"
        ],
        "answer": "CloudFront",
        "explanation": "Amazon CloudFront distributes content globally with low latency."
    },
    {
        "question": "Which AWS service is used for long-term archival storage?",
        "options": [
            "Glacier",
            "EC2",
            "VPC",
            "Lambda"
        ],
        "answer": "Glacier",
        "explanation": "Amazon S3 Glacier provides low-cost storage for long-term backups."
    },
    {
        "question": "Which AWS service creates an isolated network environment?",
        "options": [
            "CloudFormation",
            "VPC",
            "Route 53",
            "SQS"
        ],
        "answer": "VPC",
        "explanation": "Amazon VPC allows users to define their own virtual network."
    },
    {
        "question": "What does VPC stand for?",
        "options": [
            "Virtual Public Cloud",
            "Virtual Private Cloud",
            "Verified Private Cloud",
            "Virtual Protected Cloud"
        ],
        "answer": "Virtual Private Cloud",
        "explanation": "A VPC is a logically isolated network within AWS."
    },
    {
        "question": "Which AWS service is used for message queuing?",
        "options": [
            "SNS",
            "SQS",
            "EC2",
            "EBS"
        ],
        "answer": "SQS",
        "explanation": "Amazon SQS enables decoupling of distributed applications."
    },
    {
        "question": "Which AWS service is used for notifications?",
        "options": [
            "SNS",
            "RDS",
            "S3",
            "IAM"
        ],
        "answer": "SNS",
        "explanation": "Amazon SNS sends notifications through email, SMS, and other endpoints."
    },
    {
        "question": "Which AWS service allows infrastructure to be managed as code?",
        "options": [
            "CloudFormation",
            "Lambda",
            "CloudWatch",
            "Route 53"
        ],
        "answer": "CloudFormation",
        "explanation": "AWS CloudFormation uses templates to provision and manage AWS resources."
    }
]









CLOUD_QUESTIONS = [
    {
        "question": "What is Cloud Computing?",
        "options": [
            "Storing data only on local computers",
            "Delivering computing services over the Internet",
            "Using only physical servers",
            "Managing hardware manually"
        ],
        "answer": "Delivering computing services over the Internet",
        "explanation": "Cloud computing provides services such as servers, storage, databases, networking, and software through the Internet."
    },
    {
        "question": "Which of the following is a benefit of Cloud Computing?",
        "options": [
            "High upfront hardware cost",
            "Limited scalability",
            "Pay-as-you-go pricing",
            "Manual resource allocation"
        ],
        "answer": "Pay-as-you-go pricing",
        "explanation": "Users pay only for the resources they consume, reducing infrastructure costs."
    },
    {
        "question": "Which cloud service model provides virtual machines and storage?",
        "options": [
            "SaaS",
            "PaaS",
            "IaaS",
            "DaaS"
        ],
        "answer": "IaaS",
        "explanation": "Infrastructure as a Service (IaaS) provides computing resources such as servers, storage, and networking."
    },
    {
        "question": "What does SaaS stand for?",
        "options": [
            "Software as a Service",
            "System as a Service",
            "Server as a Service",
            "Security as a Service"
        ],
        "answer": "Software as a Service",
        "explanation": "SaaS delivers software applications over the Internet without requiring installation on local systems."
    },
    {
        "question": "Which of the following is an example of SaaS?",
        "options": [
            "Google Docs",
            "Amazon EC2",
            "Microsoft Azure VM",
            "Docker Engine"
        ],
        "answer": "Google Docs",
        "explanation": "Google Docs is a cloud-based software application accessible through a web browser."
    },
    {
        "question": "What does PaaS stand for?",
        "options": [
            "Platform as a Service",
            "Program as a Service",
            "Product as a Service",
            "Process as a Service"
        ],
        "answer": "Platform as a Service",
        "explanation": "PaaS provides a platform for developers to build, test, and deploy applications."
    },
    {
        "question": "Which cloud model provides maximum control over infrastructure?",
        "options": [
            "SaaS",
            "PaaS",
            "IaaS",
            "FaaS"
        ],
        "answer": "IaaS",
        "explanation": "IaaS gives users control over operating systems, storage, and deployed applications."
    },
    {
        "question": "Which deployment model is owned and operated by a third-party provider?",
        "options": [
            "Public Cloud",
            "Private Cloud",
            "Hybrid Cloud",
            "Community Cloud"
        ],
        "answer": "Public Cloud",
        "explanation": "Public clouds provide services to multiple customers over the Internet."
    },
    {
        "question": "Which deployment model is dedicated to a single organization?",
        "options": [
            "Public Cloud",
            "Hybrid Cloud",
            "Community Cloud",
            "Private Cloud"
        ],
        "answer": "Private Cloud",
        "explanation": "Private clouds offer exclusive access and greater control for one organization."
    },
    {
        "question": "What is a Hybrid Cloud?",
        "options": [
            "Combination of public and private clouds",
            "Multiple private clouds only",
            "Multiple public clouds only",
            "Local servers only"
        ],
        "answer": "Combination of public and private clouds",
        "explanation": "Hybrid cloud integrates public and private cloud environments for flexibility."
    },
    {
        "question": "Which characteristic allows cloud resources to scale automatically?",
        "options": [
            "Virtualization",
            "Elasticity",
            "Encryption",
            "Replication"
        ],
        "answer": "Elasticity",
        "explanation": "Elasticity enables resources to increase or decrease based on demand."
    },
    {
        "question": "Which technology is the foundation of cloud computing?",
        "options": [
            "Virtualization",
            "Printing",
            "Compilers",
            "Debugging"
        ],
        "answer": "Virtualization",
        "explanation": "Virtualization allows multiple virtual machines to run on a single physical server."
    },
    {
        "question": "Which of the following is NOT a cloud deployment model?",
        "options": [
            "Public Cloud",
            "Private Cloud",
            "Hybrid Cloud",
            "Sequential Cloud"
        ],
        "answer": "Sequential Cloud",
        "explanation": "Sequential Cloud is not a recognized cloud deployment model."
    },
    {
        "question": "What is measured in cloud computing to determine usage costs?",
        "options": [
            "Resource Consumption",
            "Processor Brand",
            "Monitor Size",
            "Keyboard Type"
        ],
        "answer": "Resource Consumption",
        "explanation": "Cloud providers charge based on consumed resources such as storage, bandwidth, and compute time."
    },
    {
        "question": "Which cloud feature allows access from anywhere with an Internet connection?",
        "options": [
            "Broad Network Access",
            "Local Access",
            "Hardware Access",
            "Physical Access"
        ],
        "answer": "Broad Network Access",
        "explanation": "Cloud services can be accessed from various devices over the Internet."
    },
    {
        "question": "What is Multi-Tenancy?",
        "options": [
            "One customer per server",
            "Multiple customers sharing resources securely",
            "Multiple data centers only",
            "Multiple operating systems only"
        ],
        "answer": "Multiple customers sharing resources securely",
        "explanation": "Multi-tenancy allows multiple users to share infrastructure while maintaining data isolation."
    },
    {
        "question": "Which cloud service model requires the least management from users?",
        "options": [
            "IaaS",
            "PaaS",
            "SaaS",
            "Bare Metal"
        ],
        "answer": "SaaS",
        "explanation": "In SaaS, the provider manages infrastructure, platform, and application maintenance."
    },
    {
        "question": "What is scalability in cloud computing?",
        "options": [
            "Reducing security",
            "Increasing or decreasing resources based on demand",
            "Deleting resources permanently",
            "Storing files locally"
        ],
        "answer": "Increasing or decreasing resources based on demand",
        "explanation": "Scalability ensures applications can handle changing workloads efficiently."
    },
    {
        "question": "Which of the following is a major cloud provider?",
        "options": [
            "AWS",
            "Linux",
            "Git",
            "Python"
        ],
        "answer": "AWS",
        "explanation": "AWS, Microsoft Azure, and Google Cloud are leading cloud service providers."
    },
    {
        "question": "What is the primary purpose of cloud computing?",
        "options": [
            "Increase hardware purchases",
            "Provide on-demand IT resources over the Internet",
            "Eliminate networking",
            "Replace operating systems"
        ],
        "answer": "Provide on-demand IT resources over the Internet",
        "explanation": "Cloud computing enables users to access computing resources whenever needed without managing physical infrastructure."
    }
]



@app.route('/')
def home():
    return render_template('index.html')

@app.route('/start-quiz', methods=['POST'])
def start_quiz():

    username = request.form['username']
    topic = request.form['topic']

    session['username'] = username
    session['topic'] = topic

    if topic == "AWS":
        selected_questions = AWS_QUESTIONS
    else:
        selected_questions = CLOUD_QUESTIONS

    # DEBUG
    print("================================")
    print("Topic Selected:", topic)
    print("AWS Questions:", len(AWS_QUESTIONS))
    print("Cloud Questions:", len(CLOUD_QUESTIONS))
    print("Selected Questions:", len(selected_questions))
    print("================================")

    session['quiz_questions'] = selected_questions
    session['current_question'] = 0
    session['user_answers'] = {}

    current_question = selected_questions[0]

    return render_template(
        'quiz.html',
        username=username,
        topic=topic,
        question=current_question,
        question_no=1,
        total_questions=len(selected_questions),
        selected_answer=None,
        is_first=True,
        is_last=(len(selected_questions) == 1)
    )








@app.route('/next-question', methods=['POST'])
def next_question():

    questions = session.get('quiz_questions', [])
    current_index = session.get('current_question', 0)

    answer = request.form.get('answer')

    user_answers = session.get('user_answers', {})

    if answer:
        user_answers[str(current_index)] = answer

    session['user_answers'] = user_answers

    if current_index < len(questions) - 1:
        current_index += 1

    session['current_question'] = current_index

    current_question = questions[current_index]

    selected_answer = user_answers.get(str(current_index))

    return render_template(
        'quiz.html',
        username=session['username'],
        topic=session['topic'],
        question=current_question,
        question_no=current_index + 1,
        total_questions=len(questions),
        selected_answer=selected_answer,
        is_first=(current_index == 0),
        is_last=(current_index == len(questions)-1)
    )







@app.route('/previous-question', methods=['POST'])
def previous_question():

    questions = session.get('quiz_questions', [])
    current_index = session.get('current_question', 0)

    answer = request.form.get('answer')

    user_answers = session.get('user_answers', {})

    if answer:
        user_answers[str(current_index)] = answer

    session['user_answers'] = user_answers

    if current_index > 0:
        current_index -= 1

    session['current_question'] = current_index

    current_question = questions[current_index]

    selected_answer = user_answers.get(str(current_index))

    return render_template(
        'quiz.html',
        username=session['username'],
        topic=session['topic'],
        question=current_question,
        question_no=current_index + 1,
        total_questions=len(questions),
        selected_answer=selected_answer,
        is_first=(current_index == 0),
        is_last=(current_index == len(questions)-1)
    )













@app.route('/submit-test', methods=['POST'])
def submit_test():

    questions = session.get('quiz_questions', [])

    current_index = session.get('current_question', 0)

    answer = request.form.get('answer')

    user_answers = session.get('user_answers', {})

    if answer:
        user_answers[str(current_index)] = answer

    session['user_answers'] = user_answers

    score = 0
    answered = 0

    for i, question in enumerate(questions):

        user_answer = user_answers.get(str(i))

        if user_answer:
            answered += 1

        if user_answer == question['answer']:
            score += 1

    return render_template(
        'result.html',
        username=session.get('username'),
        topic=session.get('topic'),
        score=score,
        total=len(questions),
        answered=answered,
        unanswered=len(questions) - answered
    )





@app.route('/end-test')
def end_test():

    session.clear()

    return render_template(
        'result.html',
        username='Candidate',
        topic='Assessment',
        score=0,
        total=0
    )





if __name__ == '__main__':
    app.run(debug=True,host = '0.0.0.0',port=5001)


print("AWS COUNT =", len(AWS_QUESTIONS))
print("CLOUD COUNT =", len(CLOUD_QUESTIONS))