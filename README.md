# Author History (`getAuthorHistory`)

A Python solution that fetches an author's bio (`about`) and all paginated article titles (`title` or `story_title`) from the HackerRank mock API.

## Local Setup & Usage

1. Clone this repository and navigate into the project folder.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the script (includes test cases for `epaga`, `saintamh`, `WisNorCan`, and `nonexistentuser`):
   ```bash
   python takeHomeTest.py
   ```

## AI Tools Used
* **Live Coding:** AI inline autocomplete was disabled during the coding and recording session.
* **Post-Recording Review & Documentation:** Gemini was used after recording to review for any code errors or structure/formatting improvements and to help format this `README.md`.

## Known Limitations
* **Sequential pagination:** Pages are fetched one at a time, which could be slow for authors with a very large number of pages.
* **No retry logic:** If the API experiences a temporary error, the script fails immediately instead of retrying the request.
