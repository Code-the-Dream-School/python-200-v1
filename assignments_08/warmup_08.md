Part 1: Warmup — Cloud Concepts

Cloud Concepts Question 1

the core economic model of cloud computing is it offers storage, processing power, networking -- and you only pay for what you use. It has better Scalability, Reliability and flexibility than personal servers.

Cloud Concepts Question 2
vertical scaling means upgrading the machine itself -- more CPU, more RAM, a bigger GPU -- while horizontal scaling means adding more machines and splitting the work across them.

A web app that normally handles 1,000 users per day suddenly needs to handle 100,000 after a viral product launch.
horizontal scaling apply to this because it adds more machines to split the work.

A data scientist's model training job is running too slowly, and they want a machine with a faster GPU and more RAM.
vertical scaling apply to this because they want to upgrade the machine with faster GPU and more RAM

A data pipeline that processes 10 files per run now needs to process 10,000 files per run, and the work can be split across machines.
horizontal scaling apply to this because it adds more machines to split the work.

Cloud Concepts Question 3
Gmail -> SaaS this ia an app for user to use, no maintaince
Azure Virtual Machines -> IaaS, raw computing resources, need to set up operating system, install software, configure your environment, and handle security updates. 
AWS S3 (Simple Storage Service) -> Infrastructure as a Service (IaaS) because it provides raw cloud object storage alongside compute and networking primitives.
GitHub Codespaces -> Software as a Service (SaaS) platform for code hosting, version control, and developer collaboration.
Snowflake -> Software-as-a-Service (SaaS) cloud data platform built for data warehousing, analytics, data engineering, machine learning, and AI workloads.
Supabase -> an open-source Backend-as-a-Service (BaaS) platform built around a PostgreSQL database. It combines a managed SQL database with common backend tools so you can build web, mobile, and AI apps without wiring separate services together.

Now describe IaaS, PaaS, and SaaS in your own words. For each, give one example (from the lesson or the list above) and describe what you, as the developer, are responsible for managing.
IaaS stands for Infrastructure as a Service, a cloud computing model that rents virtualized computing resources—such as servers, storage, and networking—over the internet on a pay-as-you-go basis. Instead of buying and maintaining physical data center hardware, users access these resources on demand while managing their own operating systems, applications, and data. such as Azure Virtual Machines.
Platform as a service (PaaS) is a cloud computing model that gives developers a ready-made environment to build, deploy, and manage applications without managing the underlying hardware or infrastructure. The cloud provider handles servers, storage, networking, operating systems, and runtime updates, while you focus on writing code and managing your app and data. such as AWS Elastic Beanstalk. the developer is responsible to write code and manage app and data.
Software as a service (SaaS) is a cloud computing model where a provider hosts and manages application software and delivers it to users over the internet. such as Gmail.



Cloud Concepts Question 4
What is a managed data platform like Databricks or Snowflake, and how does it differ from using a cloud provider like AWS or GCP directly? What do you gain, and what do you give up?
A managed data platform (like Databricks or Snowflake) gives you a ready-made environment for data storage, analytics, and ML on top of cloud infrastructure, so you don't have to wire up raw servers, storage, and networking yourself like you would on AWS or GCP.

What you gain: Less setup and maintenance, easier scaling, unified tools/governance, and less tie-in to one cloud host.

What you give up: Higher costs at scale (extra platform fees on top of cloud costs), less low-level control, and some lock-in to the platform's own features.


Cloud Concepts Question 5
The lesson describes a situation where the cloud is probably not the right choice. What is that situation?
If your dataset fits comfortably on a single machine and you do not have massive compute demands, local processing is often faster and cheaper. This is often the best approach when setting up an initial prototype.


Part 2: Warmup — Cloud Landscape

Cloud Landscape Question 1
1. Amazon Web Services (AWS) has the broadest service catalog of any provider. it's popular in large enterprise, a startup, or a nonprofit with engineering staff.
2. Google Cloud Platform (GCP) is strongest in data and machine learning. It's preferred in the environment that works on large-scale analytics or ML infrastructure.
3. Microsoft Azure is the dominant provider in enterprise and government settings because of its deep integration with Windows software. it's chosen mainly by large nonprofits and public-sector organizations.

Cloud Landscape Question 2
1. Supabase is easy to set up and has everything we need for free.
2. Supabase has better data structure for querying, filtering, and reasoning.
3. The table structure in Supabase makes the pipeline stages easy to inspect and debug.
I should evaluate the cloud tool by what my project need and which tool offer the right structure for it.

Cloud Landscape Question 3
1. You need to store 10 TB of image files and retrieve them by filename from any machine.
 category:  Object storage             provider or product: AWS S3
2. You need to run an ML training job on a GPU for four hours, then shut it down.
 category:  ML platform             provider or product: Azure ML
3. You need to host a web API that automatically scales up when traffic spikes and scales down when it quiets.
 category:  Compute            provider or product: GCP
4. You need to send structured data to a large language model and get a text response back.
 category:  LLM API            provider or product: Azure OpenAI

Cloud Landscape Question 4
project: build a AI agent to help analyzing data from database.
products needed: Azure OpenAI; Cloud SQL
I would guess the benefit could be a package discount offered by the provider. Then we would give up the flexibility of best suitable products for the projects.