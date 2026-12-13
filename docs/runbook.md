# Runbook

Start the local development server, check `/health`, and open the browser board. If the list shows an error, inspect the status of `/api/reports` before debugging the HTML. If the result is empty, clear the state selector and confirm the seed data loads.

Try `/api/reports?state=open&trail=Pine%20Loop` to verify that the route applies both filters. The seed data has one matching row, “Clear fallen branches.”
