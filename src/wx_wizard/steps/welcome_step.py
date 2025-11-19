# -*- coding: utf-8 -*-
import wx
from ..wizard_step import WizardStep


class WelcomeStep(WizardStep):
    """Welcome step"""
    
    def create_content(self, content_panel):
        title = wx.StaticText(content_panel, label="Welcome!")
        font = wx.Font(16, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        title.SetFont(font)
        self.content_panel_sizer.Add(title, 0, wx.ALL, 10)
        
        wizard_name = self.wizard_app.config.wizard_name if self.wizard_app.config else "Wizard"
        message_text = "Welcome to {}!\n\n".format(wizard_name)
        if self.wizard_app.config and self.wizard_app.config.short_description:
            message_text += "{}\n\n".format(self.wizard_app.config.short_description)
        message_text += "Click 'Next' to continue."
        
        message = wx.StaticText(content_panel, label=message_text)
        message_font = wx.Font(10, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_NORMAL)
        message.SetFont(message_font)
        self.content_panel_sizer.Add(message, 0, wx.ALL, 10)
        
        # Add some spacing
        self.content_panel_sizer.AddStretchSpacer()
    
    def create_process(self):
        # No process, can proceed immediately
        return None

