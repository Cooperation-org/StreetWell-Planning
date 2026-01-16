**2025 AFS Construction Ops Tech & Systems Manual**

 These docs provide a great explainer of the renovation systems we are building [PL Explainer Doc](https://docs.google.com/document/d/1HV9sbPV3qY-vAcXC5DuHppJostJYrw7lh-vxXduPZc4/edit?usp=sharing)[)   o Lider de Proyecto](https://docs.google.com/document/d/1SDjCu3a_81Z1bJu5HeGj9Q4ZYnhN5wA_xfM4_dxZnf8/edit?usp=sharing):

From our systems perspective, here is a list of project things that need to happen from start to finish (this probably needs to be turned into some kind of decision tree)

1. Rising notifies AFS it has a property under contract  
2. Rising notifies AFS it has sent out an RFP to Architects  
3. AFS assigns a PL  
4. PL and Systems Team draft construction budget  
5. Systems team generates draft work orders from [Large Renovation Work Order Templates](https://creatorapp.zoho.com/davidlidz/jobs-csv/#Report:WO_Tasks_Ready_for_Assignment)  
6. Rising notifies AFS it has settled on (purchased) a property  
7. 

-   
-   
-   
-   
-   
-   
- 

**Technical Details & Specs**

-   
- Randy built an updating script

Our three data sheets:  
“2023\_Central\_Expense\_Record”, “Work\_Order\_Budgets”, and “2025\_Zoho\_Timeclock\_Records” within the “2025AFS CENTRAL BvA ANALYZER” spreadsheet will now have fully automated data retrieval and updating processes. Using Zoho schedule functions, Google scripts and Google spreadsheets this is possible.  
This is how it works:

1) A report of each one of the mentioned sheets  is generated every 6 hours, using the Zoho schedules, then it is sent to a specific email address, in this case “[zohoreportsexport@gmail.com](mailto:zohoreportsexport@gmail.com)” this email can be changed later on for a @afsbuilds or @streetwell email.  
2) With our sheets already set up, the next step is to navigate to “Extensions”, select “Apps Script”, and begin coding.  
3) The script then uses GmailApp.search() to locate the latest email with a predefined subject (e.g., "Zoho Timeclock Records"). Once the correct email is found, the script checks for a CSV file attachment.  
4) Once it is found, the extraction of the data begins. (Depending the code, whether or not to keep formulas, rearrange columns,  etc)  
5) The script is scheduled to run automatically using Google Apps Script Triggers. Since Zoho sends reports every 6 hours, the script ensures that Google Sheets is updated every 6 hours accordingly.  
6) Someone will have to check (Miguel in this case) that the data is being accordingly updated. Then, proceed to add the respective entries in the “Data Freshness Records” sheet.  
7) The “Data Freshness Records” sheet was not automated using Google Scripts on purpose. Manually doing it will tell us whether or not the processes are running properly.    
8) This automation eliminates manual data entry, ensures data consistency, and keeps all records up to date with minimal intervention, reducing errors, saving time, and improving overall efficiency.

To know if the data has been updated or if the script has encounter any issues, follow this steps:

- Go to [https://script.google.com/home](https://script.google.com/home)  
- Log in with the email account “[info@afsbuilds.com](mailto:info@afsbuilds.com)”  
- Then, click on “All projects” and the select “AUTO UPDATE \- ZOHO TO SHEETS”  
- Finally,  go to “Triggers” 

This will show you the last time it was successfully updated and the historical error rate. As shown in the following screenshot:

![][image1]

* Zoho Project Milestone Tracker 

#### **And you may ask yourself….**

What is the ZoHo Project Milestone Tracker and what does it do?

**And you may say to yourself….**

#### **What does this tool do?**

The Milestone Tracker helps track key progress across projects. It provides a clear visual representation of each project's major checkpoints.

#### **Why did we build it?**

We built this tool to improve project visibility and efficiency. By having a system for tracking milestones, Project Leaders can stay aligned and ensure projects move forward without unnecessary delays.

#### **Why is it so cool?**

This tool shows us how long we are taking to get from one phase of the project to another which is data we can use to address system bottlenecks and breakdowns for future projects. The more we use it, the better the data it produces.  It also defines aspirational due dates which supports our Work Order process. 

#### **How will we use it?**

Generally, we will use the Milestone Tracker to:

* Set and track key project milestones.  
* Monitor progress in real time.  
* Ensure timely completion of tasks to keep projects on schedule.

  * Tool administration:  
    * (some person) will create a new project milestone record when we execute a purchase contract on a new acquisition.  
      * Systems team is notified by auto email to [info@afsbuilds.com](mailto:info@afsbuilds.com) from Rising Zoho of a new property contract  
      * Upon receipt of such a notification, AFS Dispatcher will create the new milestone form  
    * Every \_\_\_\_(period of time) (some person) will check in to the open records and do (these things)  
      * These things will be done:  
        * Checking the progress of all or some of the open projects  
        * Reaching out for missing data and updates  
          * Eg, to Yessy for an update on the water or electric service or subcontracts  
          * Eg, to Miguel about RFP’s going out  
          * Checking the permit system to verify permits have been applied for, issued, or inspections passed or failed  
        * Checking in directly with PL’s for updates and to offer support

Systems design notes:  
With a property purchase contract:

* we only have a commitment for the seller to sell us the property, we don’t actually own or have any real claim on the property.    
* Sometimes these contracts fall through, so we don’t want to start spending money until we actually go to settlement and own the property  
* The settlement period is the period of time between contract signing and settlement.  This can vary WIIIIIIIIIDEEEEEELLYYYYY.  Especially in Baltimore City.

This means, the contract date is really just a flimsy milestone or marker.  The one thing we do kinda sorta know with a contract is that somewhere around 15 days after contract is signed, we want to send and RFP to the architect.

[image1]: <data:image/png;base64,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>