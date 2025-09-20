import asyncio
from services.page_enricher import enrich_page
from utils.enrichment_status import is_enriched




from .base_page import BasePage

class M2Page(BasePage):
    def __init__(self, page, page_name="m2"):
        super().__init__(page, page_name)
        self._enriched = False

    async def _enrich_if_needed(self, force=False):
        if force or not is_enriched(self.page_name):
            await enrich_page(self.page, self.page_name)
            self._enriched = True
    async def verify_professional_details_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m2_professional_details_label_section_title_f4da4b48').is_visible()

    async def verify_your_work_and_education_information_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m2_your_work_and_education_information_label_section_info_7e81ca7a').is_visible()

    async def verify_occupation_job_title_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m2_occupation/job_title_label_occupation_info_5c3746b8').is_visible()

    async def enter_enter_your_occupation(self, value):
        await self._enrich_if_needed()
        await self.page.smartAI('m2_enter_your_occupation_textbox_occupation_e6c0ce22').fill(value)

    async def verify_company_employer_optional_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m2_company/employer_(optional)_label_company_info_11b7e47f').is_visible()

    async def enter_enter_your_company_name(self, value):
        await self._enrich_if_needed()
        await self.page.smartAI('m2_enter_your_company_name_textbox_company_6d3ee813').fill(value)

    async def verify_work_phone_optional_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m2_work_phone_(optional)_label_phone_info_eacf33cd').is_visible()

    async def enter_enter_your_work_phone(self, value):
        await self._enrich_if_needed()
        await self.page.smartAI('m2_enter_your_work_phone_textbox_phone_605f269e').fill(value)

    async def verify_education_level_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m2_education_level_label_education_info_976f1b4f').is_visible()

    async def select_select_education_level(self, value):
        await self._enrich_if_needed()
        await self.page.smartAI('m2_select_education_level_select_education_9917d00b').select_option(value)

    async def verify_years_of_experience_optional_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m2_years_of_experience_(optional)_label_experience_info_d9c8ea67').is_visible()

    async def select_select_years_of_experience(self, value):
        await self._enrich_if_needed()
        await self.page.smartAI('m2_select_years_of_experience_select_experience_2684f6ab').select_option(value)