import asyncio
from services.page_enricher import enrich_page
from utils.enrichment_status import is_enriched




from .base_page import BasePage

class M4Page(BasePage):
    def __init__(self, page, page_name="m4"):
        super().__init__(page, page_name)
        self._enriched = False

    async def _enrich_if_needed(self, force=False):
        if force or not is_enriched(self.page_name):
            await enrich_page(self.page, self.page_name)
            self._enriched = True
    async def verify_additional_information_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m4_additional_information_label_section_title_58d75407').is_visible()

    async def verify_preferences_and_additional_details_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m4_preferences_and_additional_details_label_section_subtitle_10e774ff').is_visible()

    async def verify_preferred_language_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m4_preferred_language_label_language_label_887d3c11').is_visible()

    async def select_select_preferred_language(self, value):
        await self._enrich_if_needed()
        await self.page.smartAI('m4_select_preferred_language_select_language_select_7eafd8ba').select_option(value)

    async def verify_how_did_you_hear_about_us_optional_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m4_how_did_you_hear_about_us?_(optional)_label_referral_label_64d30989').is_visible()

    async def select_select_source(self, value):
        await self._enrich_if_needed()
        await self.page.smartAI('m4_select_source_select_referral_select_6ec2e958').select_option(value)

    async def verify_linkedin_profile_optional_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m4_linkedin_profile_(optional)_label_linkedin_label_01b572c1').is_visible()

    async def enter_enter_your_linkedin_url(self, value):
        await self._enrich_if_needed()
        await self.page.smartAI('m4_enter_your_linkedin_url_textbox_linkedin_input_dcb12ab1').fill(value)

    async def verify_personal_website_optional_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m4_personal_website_(optional)_label_website_label_3ee055ee').is_visible()

    async def enter_enter_your_website_url(self, value):
        await self._enrich_if_needed()
        await self.page.smartAI('m4_enter_your_website_url_textbox_website_input_aaefb9b5').fill(value)

    async def verify_special_requirements_accessibility_needs_optional_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m4_special_requirements/accessibility_needs_(optional)_label_accessibility_label_3627bf8c').is_visible()

    async def enter_enter_any_special_requirements(self, value):
        await self._enrich_if_needed()
        await self.page.smartAI('m4_enter_any_special_requirements_textbox_accessibility_input_7b49de31').fill(value)

    async def verify_additional_notes_optional_visible(self):
        await self._enrich_if_needed()
        assert await self.page.smartAI('m4_additional_notes_(optional)_label_notes_label_711ef20e').is_visible()

    async def enter_any_additional_information_you_d_like_to_share(self, value):
        await self._enrich_if_needed()
        await self.page.smartAI('m4_any_additional_information_youd_like_to_share_textbox_notes_input_2caf53d2').fill(value)

    async def click_submit_information(self):
        await self._enrich_if_needed()
        await self.page.smartAI('m4_submit_information_button_submit_065bc37e').click()