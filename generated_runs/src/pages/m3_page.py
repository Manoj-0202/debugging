import asyncio
from services.page_enricher import enrich_page
from utils.enrichment_status import is_enriched




from .base_page import BasePage

class M3Page(BasePage):
    def __init__(self, page, page_name="m3"):
        super().__init__(page, page_name)
        self._enriched = False

    async def _enrich_if_needed(self, force=False):
        if force or not is_enriched(self.page_name):
            await enrich_page(self.page, self.page_name)
            self._enriched = True
    async def verify_address_information_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m3_address_information_label_section_header_a97d26d1').is_visible()

    async def verify_your_residential_address_details_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m3_your_residential_address_details_label_section_info_7ff284e3').is_visible()

    async def verify_street_address_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m3_street_address_label_field_label_0e23d99b').is_visible()

    async def enter_enter_your_street_address(self, value):
        await self._enrich_if_needed()
        await self.page.smartAI('m3_enter_your_street_address_textbox_street_address_2fd56be3').fill(value)

    async def verify_apartment_unit_optional_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m3_apartment/unit_(optional)_label_field_label_9aa281f9').is_visible()

    async def enter_enter_apartment_unit_number(self, value):
        await self._enrich_if_needed()
        await self.page.smartAI('m3_enter_apartment/unit_number_textbox_apartment_unit_fffbf967').fill(value)

    async def verify_city_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m3_city_label_field_label_5b044194').is_visible()

    async def enter_enter_your_city(self, value):
        await self._enrich_if_needed()
        await self.page.smartAI('m3_enter_your_city_textbox_city_a890ba11').fill(value)

    async def verify_state_province_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m3_state/province_label_field_label_ff524c0c').is_visible()

    async def enter_enter_your_state_province(self, value):
        await self._enrich_if_needed()
        await self.page.smartAI('m3_enter_your_state/province_textbox_state_province_df1645ee').fill(value)

    async def verify_zip_postal_code_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m3_zip/postal_code_label_field_label_9b8f1912').is_visible()

    async def enter_enter_your_zip_postal_code(self, value):
        await self._enrich_if_needed()
        await self.page.smartAI('m3_enter_your_zip/postal_code_textbox_zip_postal_code_ff5ae453').fill(value)

    async def verify_country_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m3_country_label_field_label_ba15b903').is_visible()

    async def select_select_your_country(self, value):
        await self._enrich_if_needed()
        await self.page.smartAI('m3_select_your_country_select_country_2f273373').select_option(value)

    async def verify_time_at_address_optional_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m3_time_at_address_(optional)_label_field_label_7fdca057').is_visible()

    async def select_select_duration(self, value):
        await self._enrich_if_needed()
        await self.page.smartAI('m3_select_duration_select_time_at_address_7df417c5').select_option(value)

    async def verify_emergency_contact_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m3_emergency_contact_label_section_header_67c5744d').is_visible()

    async def verify_contact_person_in_case_of_emergency_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m3_contact_person_in_case_of_emergency_label_section_info_038ee36f').is_visible()

    async def verify_emergency_contact_name_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m3_emergency_contact_name_label_field_label_b30549af').is_visible()

    async def enter_enter_emergency_contact_name(self, value):
        await self._enrich_if_needed()
        await self.page.smartAI('m3_enter_emergency_contact_name_textbox_emergency_contact_name_30e4ad93').fill(value)

    async def verify_relationship_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m3_relationship_label_field_label_f61dab73').is_visible()

    async def select_select_relationship(self, value):
        await self._enrich_if_needed()
        await self.page.smartAI('m3_select_relationship_select_relationship_5bfa83c4').select_option(value)

    async def verify_emergency_contact_phone_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m3_emergency_contact_phone_label_field_label_19aa405b').is_visible()

    async def enter_enter_emergency_contact_phone(self, value):
        await self._enrich_if_needed()
        await self.page.smartAI('m3_enter_emergency_contact_phone_textbox_emergency_contact_phone_eacbe57d').fill(value)

    async def verify_emergency_contact_email_optional_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m3_emergency_contact_email_(optional)_label_field_label_c6e06704').is_visible()

    async def enter_enter_emergency_contact_email(self, value):
        await self._enrich_if_needed()
        await self.page.smartAI('m3_enter_emergency_contact_email_textbox_emergency_contact_email_11a96cec').fill(value)

    async def verify_edit_with_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m3_edit_with_label_footer_info_748bcda7').is_visible()

    async def verify_lova_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m3_lova_label_footer_info_258137c8').is_visible()