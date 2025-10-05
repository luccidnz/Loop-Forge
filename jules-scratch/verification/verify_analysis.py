from playwright.sync_api import sync_playwright, expect

def run_verification():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        try:
            # 1. Navigate to the app
            page.goto("http://localhost:5173", timeout=60000)
            print("Navigated to http://localhost:5173")

            # 2. Upload a video file
            # The input is hidden, so we can't use a label. We'll target it directly.
            file_input_locator = page.locator('input[type="file"]')
            expect(file_input_locator).to_be_attached(timeout=10000)
            print("Found file input.")

            # Use a sample video from the public directory
            file_path = "public/samples/sample1.mp4"
            file_input_locator.set_input_files(file_path)
            print(f"Set input file to: {file_path}")

            # 3. Wait for the video to be loaded and the preview to be visible
            video_locator = page.locator("video")
            expect(video_locator).to_be_visible(timeout=15000)
            print("Video preview is visible.")

            # 4. Click the analyze button
            analyze_button = page.get_by_role("button", name="Analyze Video")
            expect(analyze_button).to_be_enabled(timeout=10000)
            print("Found 'Analyze Video' button.")
            analyze_button.click()
            print("Clicked 'Analyze Video' button.")

            # 5. Wait for the analysis to complete
            # We'll wait for the "Loop Candidates" heading to appear in the timeline
            # and for the loading spinner to disappear.
            expect(page.locator("text=Analyzing...")).to_be_visible(timeout=10000)
            print("Analysis in progress...")

            # The analysis can take a long time, so we'll give it a generous timeout.
            # We wait for the spinner to be gone.
            spinner_locator = page.locator('div[role="status"]') # More specific spinner locator
            expect(spinner_locator).to_be_hidden(timeout=180000) # 3 minutes, generous
            print("Analysis complete (spinner is hidden).")

            # 6. Verify that loop candidates are displayed
            candidates_header = page.get_by_role("heading", name="Loop Candidates")
            expect(candidates_header).to_be_visible(timeout=10000)
            print("Loop candidates are visible.")

            # 7. Take a screenshot for visual confirmation
            screenshot_path = "jules-scratch/verification/verification.png"
            page.screenshot(path=screenshot_path)
            print(f"Screenshot saved to {screenshot_path}")

        except Exception as e:
            print(f"An error occurred: {e}")
            page.screenshot(path="jules-scratch/verification/error.png")
        finally:
            browser.close()

if __name__ == "__main__":
    run_verification()