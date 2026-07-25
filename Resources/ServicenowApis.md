Service Now base path
https://dev266570.service-now.com/api/now/table/incident


POST  https://dev266570.service-now.com/api/now/table/incident
{
    "description": "",
    "short_description": "",
    "caller_id": "abel.tuter", // use it only
    "assigned_to": "abel.tuter", // use it only
    "impact": "", // 1 High, 2 Medium, 3 Low
    "urgency": "", // 1 High, 2 Medium, 3 Low
    "work_notes": "" // any note for the assignee
}


PATCH  https://dev266570.service-now.com/api/now/table/incident/{sys-id}
{
    "state": "O", // New, In Progress, On Hold, Resolved, Closed, Cancelled
    "assigned_to": "abel.tuter",
    "work_notes": "On ",
    "impact": "1", // 1 High, 2 Medium, 3 Low
    "urgency": "1", // 1 High, 2 Medium, 3 Low
    "caller_id": "abel.tuter"
}

To resolve using patch
{
    "state": "Closed",
    "assigned_to": "abel.tuter",
    "work_notes": "Issue is fixed and working fine now",
    "caller_id": "abel.tuter",
    "close_notes": "Issue is fixed",
    "close_code": "Duplicate"
}