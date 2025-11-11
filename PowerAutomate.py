--------------------- 05/Nov/2025 03:37 ----------------------
access approval power app
many apps are there in platforms like sap, qliksense, powerbi ...
so if i need access so i go to the form select the required apps send for approval

mangesh 
we have environments - dev, qa, sandbox 
	do we need to add dataverse (turn on)
	
Exterior competency development
	manager can fill the cometency ratings for his team
	sharepoint to powerapps - takes time more data to load 
	entra id - user related - if current user is manager then only he can submit
	manager field is in the backend 
	office 365 users connector - getmanager name, userprincipalname(),
	varDisplayModeOfContinue = lots of coading
		office365Users.UserProfileV2(User().Email).mail =varcurrentManagerBenchmarking )//managerCombobox_benchmarking.Selected.Mail
			set(varDisplayModeOfContinue = "Edit"), 
	To enable and disbale the submit button, the variable is set with above conditions
	
	
	Button - properties - DisplayMode, font, color, Height, Icon, Layout
		DisplayMode if(varDisplayModeOfContinue = "Edit", DisplayMode.Edit, DisplayMode.View)
		
Custom connector - if we have api and auth - host, method, username, headers
Saving - 	if you have added form controller 
	patch function - if you want to save some fields not all then we use patch function
		patch(
			Lookup(
					Approvers,
					ID = varID
			),
			{
				'Range From' : Value(dataCardValue39.Value),
				'Range To' : Vlaue(DataCardValue40.Value),
				'Contact Information':CollRegionConatctInformation
			}
		)
	patch is more flexible than submit form
	Submit Form - updates all the fields (sometimes gives issues then we use patch)
	
Power Automate
	Approvals - action (teams approvals app)
	
USER Access Request - Reporting services
	Requester Information
		User (Input), Manager, Job title, Comment
	Application Group - when application group is selected then applications check boxes appera
		Group 1, Group 2, Oporte, Qlikview .... Etc
	Applications - based on Selected Group
		a1, a2
	Authorization
		All Projects, All Region, Plant .... etc
	When the user saves the form from powerApps
	Then it saves the requested data in Access request sharepoint list with status (inprogress, completed, rejected)
	A power automate flow on list item creation - which then sends an email to the manager for approval
		and inserts rows in another list i.e. Application Items for all the requeted apps 
			if 5 apps were selected from form then 5 rows will be added in this list
	
	There is another list - application Item
	one flow runs every 15 mins and checks if inprogress apps 
	try catch how in power automate? 
		Scope(Action name) - Configure run after (success, fail, timeout)
		
	run a child flow - earlier it was premium 
	