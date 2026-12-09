# Product backlog (copy these into Jira)
Points use the Fibonacci scale. Priority: M = Must (MVP), S = Stretch.

## Epic 1 - Report a problem
| ID | Story | Pts | P |
|---|---|---|---|
| US-01 | As a reporter, I want to log in so that I can use my own ticket list. | 2 | M |
| US-02 | As a reporter, I want to report a problem with title, category, building and room so that maintenance knows exactly what to fix and where. | 3 | M |
| US-03 | As a reporter, I want clear error messages for invalid reports so that I can correct them. | 2 | M |
| US-04 | As a reporter, I want to see only my own tickets so that my list stays relevant. | 2 | M |
| US-17 | As a reporter, I want to attach a photo of the fault (JPG/PNG, max 5MB) so that the technician can see the problem before arriving. | 3 | M |

## Epic 2 - Track status
| ID | Story | Pts | P |
|---|---|---|---|
| US-05 | As a reporter, I want to open a ticket and see its status so that I know progress. | 3 | M |
| US-06 | As a reporter, I want to see who is assigned so that I know who is fixing it. | 2 | M |
| US-07 | As a reporter, I want my tickets protected from other reporters so that my reports stay private. | 2 | M |
| US-08 | As a reporter, I want to filter my tickets by status so that I find open ones fast. | 3 | S |

## Epic 3 - Assign technicians
| ID | Story | Pts | P |
|---|---|---|---|
| US-09 | As a dispatcher, I want to see all tickets so that I can manage the workload. | 2 | M |
| US-10 | As a dispatcher, I want to assign a New ticket to a technician so that someone owns it. | 3 | M |
| US-11 | As a dispatcher, I want assignment blocked for tickets that are not New so that a ticket never has two owners. | 3 | M |
| US-12 | As a dispatcher, I want to assign only to technicians so that data stays correct. | 2 | M |
| US-18 | As a dispatcher, I want to set a ticket's priority (Low / Normal / Urgent), with the list sorted Urgent first, so that urgent faults are handled first. | 3 | M |

## Epic 4 - Fix and close
| ID | Story | Pts | P |
|---|---|---|---|
| US-13 | As a technician, I want to see my assigned tickets so that I know my work. | 2 | M |
| US-14 | As a technician, I want to move my ticket one step forward so that status is accurate. | 3 | M |
| US-15 | As a technician, I want skipping steps blocked so that status is trustworthy (a ticket cannot be Closed before it is Fixed). | 3 | M |
| US-16 | As a technician, I want other technicians blocked from changing my ticket so that ownership is respected. | 2 | M |
| US-19 | As a dispatcher, I want Urgent tickets that stay unassigned for more than 2 hours flagged OVERDUE and highlighted, so that no urgent fault is forgotten. | 5 | M |

## Acceptance criteria (Given-When-Then) - examples to copy for every story
- **US-02** Given I am logged in as a reporter, When I submit title "Broken light", category "Electrical", building "Main Building" and room "B204", Then I see "Ticket created." and the ticket appears in my list.
- **US-03** Given I am a reporter, When I submit the title "Hi", Then I see "Title must be at least 5 characters." and no ticket is saved.
- **US-10** Given a New ticket and I am the dispatcher, When I assign it to ahmed_ehab, Then its status is Assigned and its technician is ahmed_ehab.
- **US-11** Given a ticket already Assigned, When the dispatcher assigns it again, Then I see "Only New tickets can be assigned" and the technician does not change.
- **US-14** Given a ticket Assigned to ahmed_ehab, When ahmed_ehab moves it to In Progress, Then its status is In Progress.
- **US-15** Given a ticket Assigned to ahmed_ehab, When ahmed_ehab moves it to Fixed, Then I see "Status cannot jump from Assigned to Fixed." and the status stays Assigned.
- **US-16** Given a ticket assigned to ahmed_ehab, When hisham changes the status, Then I see "Only the assigned technician can change the status."
- **US-17** Given I am a reporter, When I attach a PNG photo to my report, Then the photo is stored and shown on the ticket page; When I attach a .txt file, Then I see "Photo must be a JPG or PNG image." and no ticket is saved.
- **US-18** Given I am the dispatcher, When I set a ticket's priority to Urgent, Then I see "Priority set to Urgent." and the ticket appears at the top of the list.
- **US-19** Given an Urgent ticket was reported 3 hours ago and has no technician, When the dispatcher opens the ticket list, Then the ticket is highlighted with an OVERDUE badge; Given it was reported 30 minutes ago or already has a technician, Then it is not flagged.
- **Others:** write 1-2 Given-When-Then lines each in Jira (the stories above map to features/ scenarios).
