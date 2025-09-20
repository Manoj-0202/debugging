from pages.auto_stubs import *

from pages.base_page import *  # optional

from pages.m1_page import *  # optional

from pages.m2_page import *  # optional

from pages.m3_page import *  # optional

from pages.m4_page import *  # optional

def test_positive_simple_details_hub_lovable_app(page):
    page.goto("https://simple-details-hub.lovable.app/](https://simple-details-hub.lovable.app/")
    enter_first_name(page, "John ")
    enter_middle_name(page, "Doe")
    enter_last_name(page, "R")
    enter_email(page, "john.doe@example.com")
    enter_alternative_email(page, "doe@example.com")
    enter_phone_number(page, "1234567890")
    enter_alternative_phone_number(page, "1234567890")
    enter_date_of_birth(page, " 05-10-2025")
    enter_occupation_job_title(page, "software engineer")
    enter_company_employer_optional(page, "VNC")
    enter_work_phone_optional(page, "4358762398")
    enter_street_address(page, "Hoodi")
    enter_apartment_unit_optional(page, "100")
    enter_city(page, "Bangalore")
    enter_state_province(page, "Karnataka")
    enter_zip_postal_code(page, "560088")
    enter_emergency_contact_name(page, "hii")
    enter_emergency_contact_phone(page, "1089876543")

def test_negative_simple_details_hub_lovable_app(page):
    page.goto("https://simple-details-hub.lovable.app/](https://simple-details-hub.lovable.app/")
    enter_first_name(page, "John ")
    enter_middle_name(page, "Doe")
    enter_last_name(page, "R")
    enter_email(page, "john.doeexample.com")
    enter_alternative_email(page, "doeexample.com")
    enter_phone_number(page, "1234567890")
    enter_alternative_phone_number(page, "1234567890")
    enter_date_of_birth(page, " 05-10-2025")
    enter_occupation_job_title(page, "software engineer")
    enter_company_employer_optional(page, "VNC")
    enter_work_phone_optional(page, "4358762398")
    enter_street_address(page, "Hoodi")
    enter_apartment_unit_optional(page, "100")
    enter_city(page, "Bangalore")
    enter_state_province(page, "Karnataka")
    enter_zip_postal_code(page, "560088")
    enter_emergency_contact_name(page, "hii")
    enter_emergency_contact_phone(page, "1089876543")

def test_edge_simple_details_hub_lovable_app(page):
    page.goto("https://simple-details-hub.lovable.app/](https://simple-details-hub.lovable.app/")
    enter_first_name(page, "")
    enter_middle_name(page, "")
    enter_last_name(page, "")
    enter_email(page, "")
    enter_alternative_email(page, "")
    enter_phone_number(page, "")
    enter_alternative_phone_number(page, "")
    enter_date_of_birth(page, "")
    enter_occupation_job_title(page, "")
    enter_company_employer_optional(page, "")
    enter_work_phone_optional(page, "")
    enter_street_address(page, "")
    enter_apartment_unit_optional(page, "")
    enter_city(page, "")
    enter_state_province(page, "")
    enter_zip_postal_code(page, "")
    enter_emergency_contact_name(page, "")
    enter_emergency_contact_phone(page, "")
