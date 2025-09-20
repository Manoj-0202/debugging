import asyncio
from services.page_enricher import enrich_page
from utils.enrichment_status import is_enriched




from .base_page import BasePage

class M1Page(BasePage):
    def __init__(self, page, page_name="m1"):
        super().__init__(page, page_name)
        self._enriched = False

    async def _enrich_if_needed(self, force=False):
        if force or not is_enriched(self.page_name):
            await enrich_page(self.page, self.page_name)
            self._enriched = True
    async def verify_personal_information_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m1_personal_information_label_header_a30ee1ab').is_visible()

    async def verify_please_provide_your_personal_details_and_address_information_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m1_please_provide_your_personal_details_and_address_information_label_instruction_24feb367').is_visible()

    async def verify_personal_details_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m1_personal_details_label_section_header_e289d5b5').is_visible()

    async def verify_your_basic_personal_information_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m1_your_basic_personal_information_label_section_subheader_f1bef3c5').is_visible()

    async def verify_first_name_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m1_first_name_label_first_name_32aedc58').is_visible()

    async def enter_enter_your_first_name(self, value):
        await self._enrich_if_needed()
        await self.page.smartAI('m1_enter_your_first_name_textbox_first_name_598d56b1').fill(value)

    async def verify_middle_name_optional_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m1_middle_name_(optional)_label_middle_name_d8dfe3f1').is_visible()

    async def enter_enter_your_middle_name(self, value):
        await self._enrich_if_needed()
        await self.page.smartAI('m1_enter_your_middle_name_textbox_middle_name_4e79f3b6').fill(value)

    async def verify_last_name_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m1_last_name_label_last_name_4a95f7e1').is_visible()

    async def enter_enter_your_last_name(self, value):
        await self._enrich_if_needed()
        await self.page.smartAI('m1_enter_your_last_name_textbox_last_name_2904443a').fill(value)

    async def verify_email_address_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m1_email_address_label_email_1aa48637').is_visible()

    async def enter_enter_your_email_address(self, value):
        await self._enrich_if_needed()
        await self.page.smartAI('m1_enter_your_email_address_textbox_email_88eb32b3').fill(value)

    async def verify_alternative_email_optional_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m1_alternative_email_(optional)_label_alternative_email_c8a45ac2').is_visible()

    async def enter_enter_alternative_email(self, value):
        await self._enrich_if_needed()
        await self.page.smartAI('m1_enter_alternative_email_textbox_alternative_email_2d72269b').fill(value)

    async def verify_phone_number_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m1_phone_number_label_phone_number_8682f30f').is_visible()

    async def enter_enter_your_phone_number(self, value):
        await self._enrich_if_needed()
        await self.page.smartAI('m1_enter_your_phone_number_textbox_phone_number_d51c11ad').fill(value)

    async def verify_alternative_phone_optional_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m1_alternative_phone_(optional)_label_alternative_phone_a196531d').is_visible()

    async def enter_enter_alternative_phone(self, value):
        await self._enrich_if_needed()
        await self.page.smartAI('m1_enter_alternative_phone_textbox_alternative_phone_3e7e5176').fill(value)

    async def verify_date_of_birth_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m1_date_of_birth_label_date_of_birth_07956f6b').is_visible()

    async def enter_dd_mm_yyyy(self, value):
        await self._enrich_if_needed()
        await self.page.smartAI('m1_dd-mm-yyyy_textbox_date_of_birth_01b5c373').fill(value)

    async def verify_nationality_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m1_nationality_label_nationality_7082cee0').is_visible()

    async def select_select_your_nationality(self, value):
        await self._enrich_if_needed()
        await self.page.smartAI('m1_select_your_nationality_select_nationality_af1fbe6c').select_option(value)

    async def verify_gender_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m1_gender_label_gender_8d65c5ad').is_visible()

    async def select_select_your_gender(self, value):
        await self._enrich_if_needed()
        await self.page.smartAI('m1_select_your_gender_select_gender_e9f01535').select_option(value)

    async def verify_marital_status_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m1_marital_status_label_marital_status_ab44a3ad').is_visible()

    async def select_select_marital_status(self, value):
        await self._enrich_if_needed()
        await self.page.smartAI('m1_select_marital_status_select_marital_status_5e19cdbc').select_option(value)