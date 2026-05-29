# Automation Practice Page Test Plan

## 1. Overview

- **Application under test**: https://sqatools.in/automation-practice-page/
- **Purpose**: Define a comprehensive automated test plan for the Automation Practice Page to validate form controls, UI interactions, alerts, navigation, table handling, dynamic content, and advanced browser events.
- **Test type**: Functional automation
- **Primary framework suggestion**: Selenium / Playwright / Cypress
- **Target test suite**: End-to-end UI automation

## 2. Test Objectives

- Validate all interactive controls on the practice page.
- Verify correct behavior for data entry, selection, and submission flows.
- Validate browser alert handling and dynamic UI feedback.
- Confirm navigation links and page anchors work as expected.
- Validate special elements such as iframes, hidden fields, drag-and-drop, keyboard events, and shadow DOM.
- Identify regressions in UI behavior and input validation.

## 3. Scope

### In scope

- Text fields, password fields, and address textarea
- Radio buttons and checkboxes
- Dropdown and multi-select controls
- Buttons, submit/reset behavior, and click interactions
- JavaScript alerts: simple alert, confirm alert, prompt alert
- File upload control
- Date, time, and datetime-local pickers
- Links navigation and anchor scrolling
- Web tables and content verification
- Iframe interaction
- Hidden elements and enabled/disabled field states
- Image-based validations and mouse hover interactions
- Auto suggestions
- AJAX success and network failure simulation
- Stale element simulation
- Drag-and-drop operations
- Keyboard actions and shortcuts
- Nested shadow DOM handling

### Out of scope

- Backend API validation beyond page-level interactions
- Performance or load testing
- Accessibility testing outside basic UI flow coverage
- Non-practice page areas of the site except direct navigation targets used by tests

## 4. Test Approach

### Strategy

- Use automation to drive the browser through realistic user actions.
- Prefer end-to-end tests for feature flows and component validation.
- Use a page object model (POM) or equivalent abstraction to keep locators and actions reusable.
- Implement data-driven tests for repeatable input combinations.
- Add negative test coverage for invalid data and declined confirmations.

### Test Layers

1. **Smoke tests**: Page load, basic control availability, link navigation
2. **Functional tests**: Form input, selection controls, alerts, file upload, date/time fields
3. **Dynamic tests**: AJAX operations, stale elements, auto-suggest, shadow DOM
4. **Edge cases**: Disabled fields, hidden elements, prompt cancel behavior

## 5. Test Environment

- Browser: Chrome, Firefox, Edge
- OS: Windows (primary), macOS / Linux for cross-browser checks if available
- Automation tool: Selenium WebDriver or Playwright
- Test runner: pytest / JUnit / Mocha / Jest depending on framework
- CI: GitHub Actions, Azure Pipelines, or local pipeline

## 6. Automation Test Cases

### 6.1 Page Load and Layout

- **TC-001**: Verify the Automation Practice Page loads successfully.
- **TC-002**: Verify page title is `Automation Practice Page - SQA Tools`.
- **TC-003**: Verify main sections are visible: Text Fields, Radio Buttons, Checkboxes, Dropdown, Buttons, Alerts, File Upload, Table, Iframe, and other sections.

### 6.2 Text Inputs

- **TC-004**: Enter a valid username and password and validate both fields accept input.
- **TC-005**: Enter text into the address textarea and verify value retention.

### 6.3 Radio Buttons

- **TC-006**: Select `Male`, `Female`, and `Other` radio options and verify only one option can be selected at a time.
- **TC-007**: Verify selected radio button remains selected after switching between options.

### 6.4 Checkboxes

- **TC-008**: Toggle each checkbox (`Java`, `Python`, `Selenium`) and verify selection state.
- **TC-009**: Verify multiple checkboxes can be selected simultaneously.

### 6.5 Dropdown / Select Controls

- **TC-010**: Select each option in the single-select dropdown and verify the displayed selection.
- **TC-011**: Select multiple items in the multi-select dropdown and verify all selected values persist.

### 6.6 Buttons and Form Actions

- **TC-012**: Click the normal button and verify expected UI behavior.
- **TC-013**: Click `Submit` and verify form submission response or validation state.
- **TC-014**: Click `Reset` and verify fields return to default/empty states.

### 6.7 JavaScript Alerts

- **TC-015**: Trigger the simple alert and verify alert text; accept the alert.
- **TC-016**: Trigger the confirm alert, accept it, and verify success state.
- **TC-017**: Trigger the confirm alert, dismiss it, and verify cancel state.
- **TC-018**: Trigger the prompt alert, enter a value, accept it, and verify the entered value is processed.
- **TC-019**: Trigger the prompt alert and dismiss it; verify the cancel behavior.

### 6.8 File Upload

- **TC-020**: Upload a valid file and verify the file input displays the selected file name.
- **TC-021**: Verify error or behavior when uploading a non-supported file type if applicable.

### 6.9 Date and Time Pickers

- **TC-022**: Set a valid date on the date picker and verify the value.
- **TC-023**: Set a valid time on the time picker and verify the value.
- **TC-024**: Set a valid datetime-local value and verify it persists.

### 6.10 Links and Navigation

- **TC-025**: Click each navigation link and verify the expected destination or anchor scroll.
- **TC-026**: Click the page anchor for `Go to Bottom` and verify the page scrolls to the footer section.
- **TC-027**: Verify external links open correctly in a new tab/window if applicable.

### 6.11 Web Table

- **TC-028**: Verify the web table is present and contains expected rows and columns.
- **TC-029**: Validate specific row content, such as text values or table headers.

### 6.12 Iframe Interaction

- **TC-030**: Switch into the iframe and verify iframe content loads correctly.
- **TC-031**: Interact with an element inside the iframe and validate response.

### 6.13 Hidden and Disabled Fields

- **TC-032**: Verify the hidden element exists but is not visible by default.
- **TC-033**: Verify the enabled field accepts input and the disabled field is not editable.

### 6.14 Mouse Hover Actions

- **TC-034**: Hover over the hover target and verify the hover menu or tooltip appears.
- **TC-035**: Verify mouse hover does not appear before the action.

### 6.15 Image and UI Validation

- **TC-036**: Verify the expected image is displayed on the page.
- **TC-037**: Verify the image alt text or title if present.

### 6.16 Auto Suggestion

- **TC-038**: Type text into the auto-suggestion search box and verify suggestions appear.
- **TC-039**: Select an auto-suggestion and verify correct entry.

### 6.17 AJAX Success / Network Failure

- **TC-040**: Click `Load Success` and verify successful AJAX feedback.
- **TC-041**: Click `Simulate Network Failure` and verify the failure/error message.

### 6.18 Stale Element Simulation

- **TC-042**: Trigger and verify stale element behavior safely using a page refresh or DOM replacement.
- **TC-043**: Confirm recovery logic can re-find the element after it is recreated.

### 6.19 Drag and Drop

- **TC-044**: Perform drag-and-drop and verify the drop target receives the draggable element.
- **TC-045**: Verify drag source remains draggable and target area matches expected state after drop.

### 6.20 Keyboard Actions

- **TC-046**: Send keyboard input to a text control and verify keystrokes are entered.
- **TC-047**: Use special keys (Tab, Enter, Arrow keys) and verify focus/navigation behavior.

### 6.21 Nested Shadow DOM

- **TC-048**: Access an element inside nested shadow DOM and verify expected content.
- **TC-049**: Perform an action inside the shadow DOM and validate the result.

## 7. Test Data

- Use data-driven values for username, password, addresses, and prompt input.
- Maintain a data set that includes normal values, boundary values, and invalid/blank values.
- For date/time pickers, include valid future and past values where allowed.
- For dropdowns and multi-select, include single and multiple selection combinations.

## 8. Automation Design

### Page Objects

- `HomePage` / `PracticePage` for page-level navigation and shared methods
- `TextFieldsSection` for all text input workflows
- `ButtonsSection` for clicks and button validations
- `AlertsSection` for alert handling
- `TableSection` for table verification
- `IframeSection` for iframe switching and interaction
- `AdvancedInteractionSection` for drag/drop, hover, keyboard, and shadow DOM

### Reusable Helpers

- `waitForElement(locator)`
- `clickElement(locator)`
- `enterText(locator, value)`
- `selectOption(locator, value)`
- `handleAlert(action, text)`
- `uploadFile(locator, path)`
- `switchToIframe(locator)`
- `verifyElementHidden(locator)`
- `performDragAndDrop(source, target)`

## 9. Risk & Mitigations

- **Risk**: Dynamic content may change locators frequently.
  - **Mitigation**: Use stable selectors and data-test attributes where available.
- **Risk**: Shadow DOM and iframe access may be flaky.
  - **Mitigation**: Add explicit waits and element resolution helpers.
- **Risk**: Network-dependent AJAX tests may be unstable.
  - **Mitigation**: Use retries and validate both success and failure states.

## 10. Deliverables

- `AUTOMATION_PRACTICE_PAGE_TEST_PLAN.md`
- Automated test suite scripts for each feature area
- Test data files or fixtures
- Execution report with pass/fail results

## 11. Recommendations

- Start by automating smoke and core functional tests first.
- Add advanced interaction tests after stable page object coverage is in place.
- Use CI integration to run the suite on every commit or nightly build.
- Maintain test case IDs and mapping to page sections for traceability.
