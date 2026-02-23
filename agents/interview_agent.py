import random

class InterviewAgent:
    QUESTION_BANK = {
        "Data Analyst": {
            "Easy": [
                "What is the difference between COUNT() and COUNT(*) in SQL?",
                "Explain what a pivot table is and when you would use it.",
                "What is the purpose of data visualization?",
                "How do you handle missing values in a dataset?",
                "What is the difference between a bar chart and a histogram?",
                "What does ETL stand for, and what does it involve?",
                "Define a primary key and a foreign key in a database.",
                "What is the difference between DELETE and TRUNCATE in SQL?",
                "What is a KPI? Give two examples.",
                "Explain the difference between mean, median, and mode.",
                "What is data cleaning and why is it important?",
                "What is the difference between structured and unstructured data?",
                "What does GROUP BY do in SQL?",
                "What is a dashboard and what makes one effective?",
                "Explain what a NULL value is in SQL.",
                "What is the difference between a fact table and a dimension table?",
                "Name three common chart types and when you'd use each.",
                "What is data aggregation?",
                "What is the difference between a database and a spreadsheet?",
                "What is an outlier in data analysis?"
            ],
            "Medium": [
                "Explain the difference between INNER JOIN and LEFT JOIN with an example.",
                "How would you identify and handle outliers in your data analysis?",
                "Walk me through your approach to analyzing a new dataset.",
                "What is A/B testing and how would you design one?",
                "How do you determine which visualization type to use for different data?",
                "Explain the concept of data normalization.",
                "How do you calculate customer churn rate?",
                "What is cohort analysis and when is it useful?",
                "Explain the difference between correlation and causation.",
                "How would you validate data quality in a new dataset?",
                "What are window functions in SQL? Give an example.",
                "Describe how you would approach a time series analysis.",
                "What is a Z-score and how is it used in analysis?",
                "Explain what a Sankey diagram is and when to use it.",
                "How do you handle duplicate records in SQL?",
                "What is the difference between a LEFT JOIN and a FULL OUTER JOIN?",
                "Explain what percentile rank means in a dataset.",
                "How do you measure the success of a new product feature?",
                "What is funnel analysis and what can it tell us?",
                "How would you present complex data insights to a non-technical audience?"
            ],
            "Hard": [
                "Design a dashboard for an e-commerce company. What metrics would you include and why?",
                "You notice a sudden 20% drop in user engagement. How would you investigate?",
                "Explain how you would perform cohort analysis for a subscription service.",
                "How do you handle data quality issues in production pipelines?",
                "Describe a time when your analysis led to a significant business decision.",
                "How would you build a data pipeline from scratch for a retail business?",
                "Design a metrics framework for a ride-sharing company's operations.",
                "How do you approach root cause analysis when a KPI drops unexpectedly?",
                "Explain how you would implement a customer segmentation model using only SQL.",
                "How would you measure the ROI of a marketing campaign?",
                "Design a reporting system for a hospital to track patient outcomes.",
                "You have conflicting data from two sources — how do you reconcile them?",
                "How do you build a forecasting model for monthly revenue?",
                "Explain how you would set up an analytics infrastructure for a startup.",
                "How would you detect and prevent data drift in a production system?"
            ]
        },
        "Data Scientist": {
            "Easy": [
                "What is the difference between supervised and unsupervised learning?",
                "Explain what overfitting means in machine learning.",
                "What is a confusion matrix?",
                "What is the purpose of train-test split?",
                "Explain what feature engineering is.",
                "What is the difference between classification and regression?",
                "What is a hyperparameter?",
                "What does precision and recall measure?",
                "What is cross-validation?",
                "Explain the concept of a loss function.",
                "What is the difference between a parametric and non-parametric model?",
                "What is gradient descent?",
                "What is the curse of dimensionality?",
                "What is a decision tree?",
                "What is regularization and why is it used?",
                "Explain what a ROC curve is.",
                "What is the difference between bagging and boosting?",
                "What is natural language processing (NLP)?",
                "What is the difference between deep learning and machine learning?",
                "What is a neural network?"
            ],
            "Medium": [
                "Compare Random Forest and Gradient Boosting. When would you use each?",
                "How do you handle imbalanced datasets in classification problems?",
                "Explain the bias-variance tradeoff.",
                "What metrics would you use to evaluate a regression model?",
                "How do you prevent overfitting in neural networks?",
                "Explain the concept of feature importance.",
                "How does k-means clustering work?",
                "What is PCA and when would you use it?",
                "Explain how LSTM networks work and their typical use cases.",
                "What is transfer learning?",
                "How do you handle missing data in machine learning?",
                "Explain the difference between L1 and L2 regularization.",
                "What is the kernel trick in SVM?",
                "How would you tune hyperparameters in a model?",
                "Explain the SMOTE technique for class imbalance.",
                "What is the difference between hard and soft voting classifiers?",
                "How would you evaluate a clustering model?",
                "Explain what an attention mechanism does in transformers.",
                "What is the elbow method and when is it used?",
                "How do you choose between using MAE and RMSE as evaluation metrics?"
            ],
            "Hard": [
                "Design a recommendation system for an e-commerce platform.",
                "How would you approach a time series forecasting problem?",
                "Explain how you would deploy a machine learning model to production.",
                "Describe dimensionality reduction techniques and when to use them.",
                "How do you interpret and explain model predictions to non-technical stakeholders?",
                "Design an end-to-end fraud detection system for a bank.",
                "How would you build a real-time churn prediction pipeline?",
                "Explain how you would handle concept drift in a deployed model.",
                "Design a multimodal sentiment analysis system.",
                "How would you build a question-answering system using LLMs?",
                "How do you ensure fairness and eliminate bias in ML models?",
                "Design a system to detect anomalies in IoT sensor data.",
                "How would you build and evaluate a named entity recognition model?",
                "Explain the architecture of a transformer model in detail.",
                "How would you approach building a computer vision pipeline for defect detection?"
            ]
        },
        "Business Analyst": {
            "Easy": [
                "What is the role of a Business Analyst?",
                "Explain what a user story is.",
                "What is the difference between requirements and specifications?",
                "How do you prioritize features?",
                "What is a stakeholder?",
                "What is a use case diagram?",
                "What does SWOT analysis stand for?",
                "What is a wireframe?",
                "What is the difference between a product owner and a business analyst?",
                "What is the MoSCoW prioritization method?",
                "Define scope creep.",
                "What is a BRD (Business Requirements Document)?",
                "What is the difference between functional and non-functional requirements?",
                "What is agile methodology?",
                "What is a sprint?",
                "What is UAT (User Acceptance Testing)?",
                "What is a process flow diagram?",
                "Define ROI in a business context.",
                "What is a feasibility study?",
                "What is the purpose of a business case?"
            ],
            "Medium": [
                "How do you gather requirements from stakeholders?",
                "Explain the difference between functional and non-functional requirements.",
                "How do you handle conflicting requirements from different stakeholders?",
                "What is gap analysis?",
                "How do you measure the success of a project?",
                "Explain how you would create an as-is vs to-be process map.",
                "How do you manage stakeholder expectations throughout a project?",
                "What is a data flow diagram and when is it used?",
                "How do you write acceptance criteria for a user story?",
                "What is the difference between a use case and a user story?",
                "How would you conduct a cost-benefit analysis?",
                "How do you prioritize competing business requirements?",
                "Explain the concept of minimum viable product (MVP).",
                "How do you identify bottlenecks in a business process?",
                "What is Lean methodology and how does it apply to BA work?",
                "How do you ensure your requirements are testable?",
                "What is a RACI matrix and how do you use it?",
                "How would you handle a requirement that keeps changing?",
                "What KPIs would you define for a customer service team?",
                "Explain how you would facilitate a requirements workshop."
            ],
            "Hard": [
                "Design a process improvement strategy for a retail company.",
                "How would you conduct a cost-benefit analysis for a new feature?",
                "Describe your approach to change management.",
                "How do you handle scope creep in a project?",
                "Explain how you would create a business case for a new initiative.",
                "How would you re-engineer a broken claims process in an insurance company?",
                "Design a digital transformation roadmap for a traditional bank.",
                "How do you handle a project where stakeholders disagree on the vision?",
                "Design an analytics strategy for a mid-sized retail chain.",
                "How would you measure the business impact of a new CRM system?",
                "Design a customer onboarding process for a fintech startup.",
                "How would you approach automating a manual HR process?",
                "Explain how you would align a data analytics project with business strategy.",
                "How do you build a business case for migrating to cloud infrastructure?",
                "Describe how you would lead a system migration with minimal disruption."
            ]
        },
        "Junior ML Engineer": {
            "Easy": [
                "What is the difference between a library and a framework?",
                "What is version control and why is it important?",
                "What is a REST API?",
                "Explain what Docker is in simple terms.",
                "What is the purpose of a virtual environment in Python?",
                "What is the difference between training and inference?",
                "What is model serialization?",
                "What is a requirements.txt file?",
                "What is CI/CD?",
                "What does a model checkpoint mean?",
                "What is a batch size in model training?",
                "What is the difference between GPU and CPU training?",
                "What is model accuracy?",
                "What is an epoch in machine learning?",
                "What is data augmentation?",
                "What is a pre-trained model?",
                "What is the purpose of logging in software development?",
                "What is unit testing?",
                "What is a configuration file?",
                "What is a Jupyter notebook?"
            ],
            "Medium": [
                "How do you structure a machine learning project?",
                "Explain how you would productionize a Jupyter notebook.",
                "What is MLflow and why is it used?",
                "How do you monitor a deployed machine learning model?",
                "What is model versioning and why does it matter?",
                "How do you containerize a machine learning model using Docker?",
                "Explain how you would build a simple prediction API with Flask.",
                "What is feature scaling and which methods exist?",
                "How would you handle a model that performs well in dev but poorly in prod?",
                "What is data versioning?",
                "Explain the concept of model drift and how to detect it.",
                "What is a pipeline in scikit-learn?",
                "How would you schedule a retraining job?",
                "What is the difference between batch and online learning?",
                "How do you ensure reproducibility in ML experiments?",
                "What is the purpose of a model registry?",
                "Explain how you would debug a model giving wrong predictions.",
                "How do you test a machine learning model before deployment?",
                "What is shadow mode deployment?",
                "What is A/B testing for ML models?"
            ],
            "Hard": [
                "Design a scalable ML inference pipeline for a high-traffic application.",
                "How would you reduce model latency in a production system?",
                "Describe your approach to building an ML platform from scratch.",
                "How would you implement canary deployments for ML models?",
                "Explain how you would build a feature store.",
                "How do you handle model explainability requirements in a regulated industry?",
                "Design a real-time recommendation engine using streaming data.",
                "How would you build an auto-retraining pipeline with data quality checks?",
                "Explain how you would architect a distributed training setup.",
                "How would you handle multi-tenancy in an ML serving system?",
                "Design a system to manage ML model lifecycle end to end.",
                "How do you ensure data privacy in a machine learning pipeline?",
                "Describe how you would implement blue-green deployment for models.",
                "How would you build a cost-efficient ML training infrastructure on cloud?",
                "Explain how you'd implement model compression for edge deployment."
            ]
        },
        "BI Analyst": {
            "Easy": [
                "What does BI stand for and what is its purpose?",
                "What is the difference between OLAP and OLTP?",
                "What is a data warehouse?",
                "What is Tableau used for?",
                "What is Power BI?",
                "What is a calculated field in Tableau?",
                "What is a star schema?",
                "What is a snowflake schema?",
                "What is a KPI dashboard?",
                "What is a drill-down in BI?",
                "What is a data mart?",
                "What is DAX in Power BI?",
                "What is a heat map?",
                "What is the difference between a report and a dashboard?",
                "What is row-level security in BI?",
                "What is a blended data source in Tableau?",
                "What is a measure vs a dimension in BI?",
                "What is scheduled refresh in Power BI?",
                "What is a treemap and when to use it?",
                "What is a sparkline in data visualization?"
            ],
            "Medium": [
                "How do you optimize a slow Tableau dashboard?",
                "Explain the difference between a live connection and an extract in Tableau.",
                "How would you design a KPI tracking dashboard for a sales team?",
                "What is a DAX CALCULATE function and how is it used?",
                "How do you implement row-level security in Power BI?",
                "What is the difference between Power Query and DAX?",
                "How do you handle slowly changing dimensions in a data warehouse?",
                "Explain the concept of a semantic layer in BI.",
                "How would you connect Power BI to multiple data sources?",
                "What are best practices for dashboard design?",
                "How do you handle large datasets in Tableau without performance issues?",
                "Explain Level of Detail (LOD) expressions in Tableau.",
                "What is a conditional aggregation in BI?",
                "How do you design a multi-page BI report for executives?",
                "What is a waterfall chart and when would you use it?",
                "Explain how bookmarks work in Power BI.",
                "How would you create a dynamic title in a Tableau dashboard?",
                "What is a composite primary key in a BI data model?",
                "How do you build a cohort retention chart in Tableau?",
                "How would you use parameters to make dashboards more interactive?"
            ],
            "Hard": [
                "Design a complete BI solution for a multi-national retail chain.",
                "How would you migrate a legacy reporting system to Power BI?",
                "Explain how you would architect a real-time BI dashboard.",
                "How do you handle data governance in a BI environment?",
                "Design a self-service BI platform for business users.",
                "How would you build a predictive analytics layer into Power BI?",
                "Explain your approach to building a data model for financial reporting.",
                "How do you manage version control for Power BI or Tableau reports?",
                "Design a BI strategy for a healthcare organization.",
                "How would you implement a centralized metrics store for a large organization?",
                "How do you ensure BI reports remain accurate as underlying data changes?",
                "Describe how you'd implement incremental refresh in Power BI at scale.",
                "How would you build a composite model in Power BI with mixed storage modes?",
                "Design an executive scorecard with drill-through capabilities.",
                "How would you ensure accessibility compliance in dashboard design?"
            ]
        },
        "Data Engineer": {
            "Easy": [
                "What is a data pipeline?",
                "What is the difference between a data lake and a data warehouse?",
                "What is Apache Kafka?",
                "What is Apache Spark?",
                "What is the difference between batch and stream processing?",
                "What is a schema in a database?",
                "What is partitioning in a database?",
                "What is indexing and why is it important?",
                "What is the difference between SQL and NoSQL databases?",
                "What is Airflow used for?",
                "What is a DAG (Directed Acyclic Graph) in Airflow?",
                "What is a data catalog?",
                "What is the difference between row-oriented and column-oriented storage?",
                "What is data lineage?",
                "What is a message queue?",
                "What is the difference between hot and cold data storage?",
                "What is a managed service in cloud computing?",
                "What is sharding in databases?",
                "What is a data contract?",
                "What is the difference between ELT and ETL?"
            ],
            "Medium": [
                "How would you design a scalable ETL pipeline?",
                "Explain how Apache Spark handles data partitioning.",
                "How do you ensure data quality in a pipeline?",
                "What is the medallion architecture (Bronze, Silver, Gold)?",
                "How would you handle late-arriving data in a streaming pipeline?",
                "Explain the concept of idempotency in data pipelines.",
                "How do you optimize a slow SQL query?",
                "What is Change Data Capture (CDC)?",
                "How would you monitor a data pipeline in production?",
                "What is the difference between at-least-once and exactly-once delivery?",
                "How would you build a data quality framework?",
                "Explain how you would handle schema evolution in a data warehouse.",
                "What is a slowly changing dimension Type 2?",
                "How would you implement data partitioning strategies in Spark?",
                "Explain the differences between Kafka and RabbitMQ.",
                "How do you manage secrets and credentials in a data pipeline?",
                "What is dbt (data build tool) and how does it work?",
                "How would you backfill a historical data pipeline?",
                "What is a data mesh architecture?",
                "How do you test data pipelines?"
            ],
            "Hard": [
                "Design a real-time data platform for a fintech company processing 1M events/sec.",
                "How would you build a fault-tolerant distributed data processing system?",
                "Explain how you'd architect a lakehouse for a large enterprise.",
                "How do you implement data observability at scale?",
                "Design a multi-cloud data platform with disaster recovery.",
                "How would you optimize Spark jobs for massive datasets?",
                "Design a cost-efficient data pipeline on AWS or GCP.",
                "How would you implement a streaming ML feature engineering pipeline?",
                "Explain how you'd manage data contracts between teams.",
                "How do you handle PII data in compliance with GDPR in your pipelines?",
                "Design a system for real-time fraud detection using streaming data.",
                "How would you implement a global data replication strategy?",
                "Explain how you'd orchestrate a complex multi-dependency DAG in Airflow.",
                "How would you build a metadata-driven pipeline framework?",
                "Design a data archiving and retrieval strategy for petabyte-scale data."
            ]
        },
        "Product Analyst": {
            "Easy": [
                "What is product analytics?",
                "What is a DAU/MAU ratio?",
                "What is a conversion rate?",
                "What is user retention?",
                "What is the difference between a session and a user?",
                "What is a product funnel?",
                "What is a North Star metric?",
                "What is event tracking?",
                "What is the difference between quantitative and qualitative research?",
                "What is NPS (Net Promoter Score)?",
                "What is a user journey map?",
                "What is bounce rate?",
                "What is cohort retention?",
                "What does time-to-value mean?",
                "What is an activation metric?",
                "What is stickiness in product analytics?",
                "What is a product backlog?",
                "What is a heatmap in product analytics?",
                "What is feature adoption?",
                "What is the AARRR framework?"
            ],
            "Medium": [
                "How would you define and measure product-market fit?",
                "How do you set up an A/B test for a new feature?",
                "Walk me through how you would analyze a drop in DAU.",
                "What is the difference between engagement and retention metrics?",
                "How would you prioritize which metrics to track for a new product?",
                "How do you measure the impact of a new onboarding flow?",
                "What is statistical significance and why does it matter in experiments?",
                "How do you identify power users in a product?",
                "What is the difference between leading and lagging indicators?",
                "How would you analyze the impact of a pricing change?",
                "How do you build a retention curve and what does it tell you?",
                "What is instrumentation and how do you set it up for a new feature?",
                "How do you decide if a feature should be sunset?",
                "Explain how you'd measure the success of a notification strategy.",
                "What is Griffin's hierarchy of user needs?",
                "How would you track and analyze a multi-step user flow?",
                "What is the difference between average and median session length, and which matters more?",
                "How do you segment users for analysis?",
                "How would you analyze virality in a social product?",
                "What is holdout testing?"
            ],
            "Hard": [
                "Design a complete analytics strategy for a new mobile app launch.",
                "How would you build a churn prediction model for a SaaS product?",
                "Design a growth metrics framework for a marketplace business.",
                "How would you measure the network effects of a social platform?",
                "How do you approach experimentation when you have limited traffic?",
                "Design a system to track feature ROI across the product lifecycle.",
                "How would you build a customer lifetime value model?",
                "Explain how you'd conduct a multi-touch attribution analysis.",
                "How would you identify the cause of a sudden spike in user drop-off?",
                "Design a metrics dashboard for a two-sided marketplace.",
                "How would you evaluate the long-term impact of a referral program?",
                "How do you prioritize experiments when multiple teams want to test simultaneously?",
                "How would you build a user segmentation framework using behavioral data?",
                "Describe how you'd design a self-serve analytics platform for PMs.",
                "How would you measure and improve the onboarding experience for B2B users?"
            ]
        },
        "Marketing Analyst": {
            "Easy": [
                "What is a marketing funnel?",
                "What is CTR (click-through rate)?",
                "What is CAC (Customer Acquisition Cost)?",
                "What is LTV (Lifetime Value)?",
                "What is ROI in marketing?",
                "What is the difference between organic and paid traffic?",
                "What is a conversion in digital marketing?",
                "What is Google Analytics used for?",
                "What is a UTM parameter?",
                "What is email open rate?",
                "What is impressions vs reach?",
                "What is a landing page?",
                "What is SEO?",
                "What is CPM?",
                "What is a target audience?",
                "What is retargeting?",
                "What is churn in a marketing context?",
                "What is a lead?",
                "What is a media mix?",
                "What is brand awareness?"
            ],
            "Medium": [
                "How would you measure the effectiveness of a digital marketing campaign?",
                "Explain what multi-touch attribution means.",
                "How do you calculate customer lifetime value?",
                "How would you design an email marketing A/B test?",
                "What is marketing mix modeling?",
                "How would you optimize a Google Ads campaign?",
                "How do you segment a customer base for targeted campaigns?",
                "Explain how you'd build a churn prediction model for marketing use.",
                "How would you use cohort analysis to improve a retention campaign?",
                "What is a lookalike audience and how is it used?",
                "How do you determine the optimal marketing budget allocation?",
                "What is incrementality testing in marketing?",
                "How do you measure brand lift?",
                "What is the difference between first-touch and last-touch attribution?",
                "How would you evaluate the impact of a content marketing strategy?",
                "What is RFM analysis?",
                "How would you build a customer journey map using data?",
                "How do you measure social media ROI?",
                "What is demand forecasting in a marketing context?",
                "How would you identify seasonal trends in marketing performance data?"
            ],
            "Hard": [
                "Design a full data-driven marketing analytics strategy for a D2C brand.",
                "How would you build a media mix model from scratch?",
                "Design a personalization engine for email marketing campaigns.",
                "How would you measure the true incremental impact of a TV campaign?",
                "How do you build a customer scoring model for lead prioritization?",
                "Design a framework to unify online and offline marketing attribution.",
                "How would you handle privacy restrictions impacting tracking (e.g., iOS 14)?",
                "How would you build an automated reporting system for a marketing team?",
                "Design a loyalty program analytics framework.",
                "How would you forecast marketing campaign performance before launch?",
                "How do you build a propensity-to-buy model for targeted offers?",
                "Design a cross-channel attribution model using machine learning.",
                "How would you evaluate competitive positioning using data?",
                "Describe how you'd optimize a subscription box business's growth metrics.",
                "How would you run an always-on experimentation program for a marketing team?"
            ]
        },
        "Financial Analyst": {
            "Easy": [
                "What is a balance sheet?",
                "What is an income statement?",
                "What is cash flow?",
                "What is EBITDA?",
                "What is the difference between revenue and profit?",
                "What is a P&L statement?",
                "What is ROE (Return on Equity)?",
                "What is working capital?",
                "What is NPV (Net Present Value)?",
                "What is IRR (Internal Rate of Return)?",
                "What is financial modeling?",
                "What is variance analysis?",
                "What is a budget forecast?",
                "What is the difference between capex and opex?",
                "What is depreciation?",
                "What is a gross margin?",
                "What is an audit?",
                "What is accounts payable vs accounts receivable?",
                "What is EPS (Earnings Per Share)?",
                "What is a financial ratio?"
            ],
            "Medium": [
                "How do you build a 3-statement financial model?",
                "What is sensitivity analysis and how do you use it?",
                "How would you value a company using DCF analysis?",
                "Explain the difference between operating and financial leverage.",
                "How do you identify financial risks in a business model?",
                "What is a scenario analysis and when is it useful?",
                "How do you analyze a company's liquidity position?",
                "What is the difference between horizontal and vertical analysis?",
                "How would you build a budget model for a department?",
                "What is working capital optimization?",
                "How do you calculate the break-even point for a business?",
                "What is the difference between GAAP and IFRS accounting?",
                "How would you analyze the profitability of a new product line?",
                "What is a waterfall chart in financial reporting?",
                "How do you conduct a financial due diligence review?",
                "What is Monte Carlo simulation in financial modeling?",
                "How do you forecast revenue for a SaaS business?",
                "What is the difference between equity and debt financing?",
                "How would you analyze a company's debt covenants?",
                "What is a rolling forecast?"
            ],
            "Hard": [
                "Build a complete LBO (Leveraged Buyout) model from scratch — walk me through your approach.",
                "How would you value a pre-revenue startup?",
                "Design a financial reporting framework for a multinational company.",
                "How do you assess the financial viability of a major capital investment?",
                "Explain how you'd model the impact of currency fluctuations on a global business.",
                "Design a FP&A process for a high-growth SaaS company.",
                "How would you approach building a credit risk scoring model?",
                "How do you use data analytics to detect financial fraud?",
                "Design a scenario planning model for a business facing market disruption.",
                "How would you build a unit economics model for a marketplace business?",
                "How would you analyze the financial impact of an M&A deal?",
                "Design a treasury management system for a mid-sized corporation.",
                "How would you stress-test a company's balance sheet?",
                "Explain how you'd evaluate a company's capital allocation strategy.",
                "How would you build a dynamic pricing model for a financial services product?"
            ]
        },
        "SQL Developer": {
            "Easy": [
                "What is a primary key?",
                "What is the difference between WHERE and HAVING?",
                "What is a VIEW in SQL?",
                "What is normalization?",
                "What is the difference between UNION and UNION ALL?",
                "What is a stored procedure?",
                "What is a trigger in SQL?",
                "What is an index in a database?",
                "What does DISTINCT do in SQL?",
                "What is the difference between CHAR and VARCHAR?",
                "What is a transaction in SQL?",
                "What is ACID in databases?",
                "What is a subquery?",
                "What is the difference between DELETE and DROP?",
                "What is an alias in SQL?",
                "What is a CASE WHEN statement?",
                "What does COALESCE do?",
                "What is an OUTER JOIN?",
                "What is a schema in SQL?",
                "What is the purpose of the ORDER BY clause?"
            ],
            "Medium": [
                "What are window functions? Give three examples.",
                "How do you find the second highest salary in a table?",
                "What is a CTE (Common Table Expression) and when would you use it?",
                "How would you identify and remove duplicate rows in SQL?",
                "What is the difference between a clustered and non-clustered index?",
                "Explain how query optimization works in SQL.",
                "How would you write a recursive CTE?",
                "What is a self-join? Give a real-world example.",
                "How do you pivot rows into columns in SQL?",
                "What is a lateral join?",
                "How would you calculate a running total using SQL?",
                "What is a materialized view?",
                "How do you handle NULL values in aggregations?",
                "What is query execution plan and how do you read it?",
                "How would you implement pagination in SQL?",
                "Explain the concept of database partitioning.",
                "What is a full-text search index?",
                "How do you calculate a 7-day moving average in SQL?",
                "What is the difference between IN and EXISTS?",
                "How would you detect gaps in sequential data using SQL?"
            ],
            "Hard": [
                "Design a database schema for a multi-tenant SaaS application.",
                "How would you optimize a SQL query that's running for over 10 minutes?",
                "Explain how you'd implement row-level security in a database.",
                "Design a schema to handle hierarchical data (e.g., org chart).",
                "How would you build a real-time leaderboard using SQL?",
                "How do you handle slowly changing dimensions in a SQL data warehouse?",
                "Explain how you'd architect a high-write, high-read database system.",
                "How would you implement change data capture using SQL triggers?",
                "Design a SQL-based audit logging system.",
                "How would you write a query to detect fraudulent transaction patterns?",
                "How do you build a graph traversal query using recursive CTEs?",
                "How would you optimize a database for analytical workloads?",
                "Design a schema for a time-series events database.",
                "How would you handle deadlocks in a high-concurrency SQL environment?",
                "How would you implement a full ETL pipeline using only SQL stored procedures?"
            ]
        }
    }

    def generate_questions(self, role, difficulty, num_questions=7):
        questions = self.QUESTION_BANK.get(role, self.QUESTION_BANK["Data Analyst"])
        easy = questions.get("Easy", [])
        medium = questions.get("Medium", [])
        hard = questions.get("Hard", [])

        if difficulty == "Easy":
            selected = random.sample(easy, min(4, len(easy))) + random.sample(medium, min(3, len(medium)))
        elif difficulty == "Medium":
            selected = random.sample(easy, min(2, len(easy))) + random.sample(medium, min(3, len(medium))) + random.sample(hard, min(2, len(hard)))
        else:
            selected = random.sample(medium, min(3, len(medium))) + random.sample(hard, min(4, len(hard)))

        random.shuffle(selected)
        return selected[:num_questions]

    def evaluate_interview(self, role, questions, answers):
        total_questions = len(questions)
        evaluation = {
            'total_questions': total_questions,
            'answered': len([a for a in answers if a['answer'].strip()]),
            'strengths': [],
            'improvements': [],
            'overall_score': 0,
            'feedback': ''
        }
        answer_lengths = [len(a['answer'].split()) for a in answers]
        avg_length = sum(answer_lengths) / len(answer_lengths) if answer_lengths else 0
        score = 0

        if avg_length > 60:
            score += 30
            evaluation['strengths'].append("Detailed and comprehensive answers")
        elif avg_length > 25:
            score += 20
            evaluation['improvements'].append("Provide more detailed explanations")
        else:
            score += 10
            evaluation['improvements'].append("Answers are too brief — elaborate more")

        technical_keywords = ['data', 'analysis', 'model', 'sql', 'python', 'algorithm',
                              'machine', 'learning', 'visualization', 'database', 'statistics',
                              'pipeline', 'feature', 'query', 'table', 'schema', 'metric',
                              'dashboard', 'report', 'forecast', 'cluster', 'classification']

        keyword_count = sum([1 for a in answers for keyword in technical_keywords
                             if keyword in a['answer'].lower()])

        if keyword_count > 20:
            score += 30
            evaluation['strengths'].append("Strong technical vocabulary demonstrated")
        elif keyword_count > 8:
            score += 20
            evaluation['strengths'].append("Good use of technical terms")
        else:
            evaluation['improvements'].append("Use more domain-specific technical terminology")

        if all(len(a['answer']) > 15 for a in answers):
            score += 20
            evaluation['strengths'].append("Consistent response quality throughout")
        else:
            evaluation['improvements'].append("Maintain consistency across all answers")

        score += 20

        evaluation['overall_score'] = min(score, 100)

        if evaluation['overall_score'] >= 80:
            evaluation['feedback'] = "Excellent performance! You demonstrated strong knowledge and communication skills."
        elif evaluation['overall_score'] >= 60:
            evaluation['feedback'] = "Good effort! With some improvements in the mentioned areas, you'll be interview-ready."
        elif evaluation['overall_score'] >= 40:
            evaluation['feedback'] = "Fair performance. Focus on the improvement areas and practice more technical concepts."
        else:
            evaluation['feedback'] = "Keep practicing! Review the fundamental concepts and try to elaborate more in your answers."

        return evaluation
