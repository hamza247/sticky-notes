# Manual Test Report

## Test 1: Open homepage
I opened `http://127.0.0.1:8000/`.

Expected result: The homepage should load.

Result: Passed.

## Test 2: Create a note
I clicked `Add Note`, entered a title and content, and clicked `Save`.

Expected result: The note should be saved and shown on the notes list page.

Result: Passed.

## Test 3: View note details
I clicked the note title from the homepage.

Expected result: The detail page should show the full note title and content.

Result: Passed.

## Test 4: Edit a note
I clicked `Edit Note`, changed the title and content, and clicked `Save`.

Expected result: The updated note should appear on the notes list page.

Result: Passed.

## Test 5: Delete a note
I clicked `Delete Note` and confirmed the deletion.

Expected result: The note should be removed from the homepage.

Result: Passed.

## Test 6: Form validation
I tried to save a note with empty fields.

Expected result: The form should not save the note.

Result: Passed.
