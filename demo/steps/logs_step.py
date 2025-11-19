# -*- coding: utf-8 -*-
import sys
import os
import wx
import time

# Add src to path for imports
parent_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
src_dir = os.path.join(parent_dir, 'src')
if src_dir not in sys.path:
    sys.path.insert(0, src_dir)

from wx_wizard import WizardStep, WizardProcess


class LogsProcess(WizardProcess):
    """Process with logging"""
    
    def __init__(self, logger, state_callback, should_fail=False):
        super().__init__(logger=logger, state_callback=state_callback)
        self.should_fail = should_fail
        self.logs = [
            "[INFO] Initializing wizard...",
            "[INFO] Checking system requirements...",
            "[OK] System requirements met",
            "[INFO] Preparing files...",
            "[INFO] Copying files to target directory...",
            "[OK] Files copied successfully",
            "[INFO] Creating registry entries...",
            "[OK] Registry updated",
            "[INFO] Registering services...",
            "[OK] Services registered",
            "[INFO] Creating shortcuts...",
            "[OK] Shortcuts created",
            "[INFO] Updating environment variables...",
            "[OK] Environment variables updated",
            "[INFO] Finalizing wizard...",
        ]
    
    def run(self):
        """Stream logs (runs in separate thread)"""
        self.start_time = time.time()
        
        # If should fail and no logger, complete with error immediately
        if self.should_fail and not self.logger:
            time.sleep(0.1)  # Small delay
            if not self.is_cancelled():
                self.set_success(False)
            return
        
        # Output logs line by line with cancellation check
        for log in self.logs:
            if self.is_cancelled():
                break
            
            self.log(log)
            time.sleep(0.5)  # Delay between logs
        
        # All logs added
        if not self.is_cancelled():
            if self.should_fail:
                self.log("[ERROR] Wizard completed with error!")
                self.set_success(False)
            else:
                self.log("[SUCCESS] Wizard completed successfully!")
                self.set_success(True)
        
        # If cancelled, complete with failure
        if self.is_cancelled():
            self.set_success(False)


class LogsStep(WizardStep):
    """Step with logs"""
    
    def create_content(self, content_panel):
        # Check if error was selected in previous step BEFORE creating content
        from .checkbox_step import CheckboxStep
        
        checkbox_step = None
        for step in self.wizard_app.steps:
            if isinstance(step, CheckboxStep):
                checkbox_step = step
                break
        
        self.should_fail = checkbox_step and checkbox_step.error_checkbox
        
        # If should fail, don't show console, process will complete immediately
        if self.should_fail:
            title = wx.StaticText(content_panel, label="Checking Status")
            font = wx.Font(16, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
            title.SetFont(font)
            self.content_panel_sizer.Add(title, 0, wx.ALL, 10)
            
            info = wx.StaticText(content_panel, label="Checking wizard status...")
            self.content_panel_sizer.Add(info, 0, wx.ALL, 10)
            self.content_panel_sizer.AddStretchSpacer()
            return
        
        title = wx.StaticText(content_panel, label="Processing")
        font = wx.Font(16, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        title.SetFont(font)
        self.content_panel_sizer.Add(title, 0, wx.ALL, 10)
        
        info = wx.StaticText(content_panel, label="Processing...")
        self.content_panel_sizer.Add(info, 0, wx.ALL, 10)
        
        # Text control for logs (read-only, multi-line)
        self.log_text = wx.TextCtrl(content_panel, 
                                    style=wx.TE_MULTILINE | wx.TE_READONLY | wx.TE_WORDWRAP,
                                    size=(-1, 300))
        # Use system colors
        self.log_text.SetBackgroundColour(wx.SystemSettings.GetColour(wx.SYS_COLOUR_WINDOW))
        self.log_text.SetForegroundColour(wx.SystemSettings.GetColour(wx.SYS_COLOUR_WINDOWTEXT))
        
        # Use monospace font for logs
        font = wx.Font(9, wx.FONTFAMILY_TELETYPE, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_NORMAL)
        self.log_text.SetFont(font)
        
        self.content_panel_sizer.Add(self.log_text, 1, wx.EXPAND | wx.ALL, 10)
    
    def create_process(self):
        # If should fail, create process that completes with error immediately
        if self.should_fail:
            process = LogsProcess(
                logger=None,  # No logger, as console is not shown
                state_callback=self._on_process_complete,
                should_fail=True
            )
            return process
        
        # Create logging process
        process = LogsProcess(
            logger=self.log_text,
            state_callback=self._on_process_complete,
            should_fail=False
        )
        
        return process

