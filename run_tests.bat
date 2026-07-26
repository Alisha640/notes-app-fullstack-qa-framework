@echo off

rem 1. Run the tests on Chrome (cleans out old history first)
py -m pytest --browser chrome --headless --alluredir=reports/allure-results --clean-alluredir

rem 2. Run the tests on Firefox (appends these results to the same folder)
py -m pytest --browser firefox --headless --alluredir=reports/allure-results

rem 3. Converts all collected results to a unified HTML report
call allure generate reports/allure-results -o reports/allure-report --clean

rem 4. Open the final HTML report in your browser
call allure open reports/allure-report