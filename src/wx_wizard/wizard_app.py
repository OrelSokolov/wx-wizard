# -*- coding: utf-8 -*-
import wx
import re
from .wizard_config import WizardConfig
from .enums import StepStatus


class WizardApp(wx.Frame):
    """
    Main wizard class. Standard component that doesn't change.
    Built from WizardStep objects.
    """
    
    def __init__(self, parent=None, steps=None, config=None):
        """
        Args:
            parent: parent window (optional)
            steps: list of WizardStep objects (can be set later via set_steps)
            config: WizardConfig object (optional, creates default if not provided)
        """
        self.config = config or WizardConfig()
        
        # Create main frame
        title = self.config.wizard_name
        if self.config.short_description:
            title = "{} - {}".format(title, self.config.short_description)
        
        super().__init__(parent, wx.ID_ANY, title, 
                        size=(750, 550),
                        style=wx.DEFAULT_FRAME_STYLE)
        
        # Set minimum size
        self.SetMinSize((700, 500))
        
        # Default steps (can be overridden)
        self._welcome_step = None
        self._end_fail_step = None
        self._end_success_step = None
        
        # Initialize default steps
        self._init_default_steps()
        
        self.steps = []
        self.current_step_index = 0
        
        # Create UI
        self._create_ui()
        
        # Set steps if provided
        if steps:
            self.set_steps(steps)
        
        # Center window
        self.Center()
    
    def _create_ui(self):
        """Create the wizard UI"""
        # Get system colors
        window_bg = wx.SystemSettings.GetColour(wx.SYS_COLOUR_WINDOW)
        
        # Main container
        main_panel = wx.Panel(self)
        main_panel.SetBackgroundColour(window_bg)
        main_sizer = wx.BoxSizer(wx.HORIZONTAL)
        main_panel.SetSizer(main_sizer)
        
        # Sidebar for steps list
        self.sidebar_panel = wx.Panel(main_panel)
        self.sidebar_panel.SetBackgroundColour(window_bg)
        sidebar_sizer = wx.BoxSizer(wx.VERTICAL)
        self.sidebar_panel.SetSizer(sidebar_sizer)
        
        # Sidebar title
        sidebar_title = wx.StaticText(self.sidebar_panel, label="Steps")
        sidebar_title.SetBackgroundColour(window_bg)
        font = wx.Font(12, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        sidebar_title.SetFont(font)
        sidebar_sizer.Add(sidebar_title, 0, wx.ALL, 10)
        
        # Steps list (will be populated)
        self.steps_list_panel = wx.Panel(self.sidebar_panel)
        self.steps_list_panel.SetBackgroundColour(window_bg)
        self.steps_list_sizer = wx.BoxSizer(wx.VERTICAL)
        self.steps_list_panel.SetSizer(self.steps_list_sizer)
        sidebar_sizer.Add(self.steps_list_panel, 1, wx.EXPAND | wx.ALL, 5)
        
        # Add separator
        separator = wx.StaticLine(main_panel, style=wx.LI_VERTICAL)
        
        # Right side container
        right_panel = wx.Panel(main_panel)
        right_panel.SetBackgroundColour(window_bg)
        right_sizer = wx.BoxSizer(wx.VERTICAL)
        right_panel.SetSizer(right_sizer)
        
        # Content area for steps
        self.content_panel = wx.Panel(right_panel)
        # Use system background color
        self.content_panel.SetBackgroundColour(window_bg)
        right_sizer.Add(self.content_panel, 1, wx.EXPAND | wx.ALL, 20)
        
        # Navigation buttons
        nav_panel = wx.Panel(right_panel)
        nav_panel.SetBackgroundColour(window_bg)
        nav_sizer = wx.BoxSizer(wx.HORIZONTAL)
        nav_panel.SetSizer(nav_sizer)
        
        self.back_btn = wx.Button(nav_panel, label="< Back")
        self.back_btn.Bind(wx.EVT_BUTTON, self._on_back)
        nav_sizer.Add(self.back_btn, 0, wx.ALL, 5)
        
        nav_sizer.AddStretchSpacer()
        
        self.cancel_btn = wx.Button(nav_panel, label="Cancel")
        self.cancel_btn.Bind(wx.EVT_BUTTON, self._on_cancel)
        nav_sizer.Add(self.cancel_btn, 0, wx.ALL, 5)
        
        self.next_btn = wx.Button(nav_panel, label="Next >")
        self.next_btn.Bind(wx.EVT_BUTTON, self._on_next)
        nav_sizer.Add(self.next_btn, 0, wx.ALL, 5)
        
        right_sizer.Add(nav_panel, 0, wx.EXPAND | wx.ALL, 10)
        
        # Add to main sizer
        main_sizer.Add(self.sidebar_panel, 0, wx.EXPAND | wx.ALL, 0)
        main_sizer.Add(separator, 0, wx.EXPAND | wx.ALL, 0)
        main_sizer.Add(right_panel, 1, wx.EXPAND | wx.ALL, 0)
        
        # Set main panel as content
        main_sizer = wx.BoxSizer(wx.VERTICAL)
        self.SetSizer(main_sizer)
        main_sizer.Add(main_panel, 1, wx.EXPAND)
    
    def _init_default_steps(self):
        """Initialize default welcome, end_fail, and end_success steps"""
        try:
            from .steps.welcome_step import WelcomeStep
            from .steps.end_with_fail_step import EndWithFailStep
            from .steps.end_success_step import EndSuccessStep
            
            self._welcome_step = WelcomeStep(self)
            self._end_fail_step = EndWithFailStep(self)
            self._end_success_step = EndSuccessStep(self)
        except ImportError:
            # If default steps not available, create minimal stubs
            from .wizard_step import WizardStep
            
            class DefaultWelcomeStep(WizardStep):
                def create_content(self, content_panel):
                    title = wx.StaticText(content_panel, label="Welcome")
                    font = wx.Font(16, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
                    title.SetFont(font)
                    self.content_panel_sizer.Add(title, 0, wx.ALL, 10)
                
                def create_process(self):
                    return None
            
            class DefaultEndFailStep(WizardStep):
                def create_content(self, content_panel):
                    title = wx.StaticText(content_panel, label="Error")
                    font = wx.Font(16, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
                    title.SetFont(font)
                    title.SetForegroundColour(wx.Colour(255, 0, 0))
                    self.content_panel_sizer.Add(title, 0, wx.ALL, 10)
                
                def create_process(self):
                    return None
            
            class DefaultEndSuccessStep(WizardStep):
                def create_content(self, content_panel):
                    title = wx.StaticText(content_panel, label="Success")
                    font = wx.Font(16, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
                    title.SetFont(font)
                    title.SetForegroundColour(wx.Colour(0, 128, 0))
                    self.content_panel_sizer.Add(title, 0, wx.ALL, 10)
                
                def create_process(self):
                    return None
            
            self._welcome_step = DefaultWelcomeStep(self)
            self._end_fail_step = DefaultEndFailStep(self)
            self._end_success_step = DefaultEndSuccessStep(self)
    
    def _is_end_fail_step(self, step):
        """Check if step is EndWithFailStep instance"""
        return step and step.__class__.__name__ == 'EndWithFailStep'
    
    def _is_end_success_step(self, step):
        """Check if step is EndSuccessStep instance"""
        return step and step.__class__.__name__ == 'EndSuccessStep'
    
    def _has_step_in_list(self, steps, step_type):
        """Check if step list contains step of given type"""
        checker = self._is_end_fail_step if step_type == 'fail' else self._is_end_success_step
        return any(checker(s) for s in steps)
    
    def _navigate_to_fail_step(self):
        """Navigate to end fail step, adding it if necessary. Returns True if navigated."""
        if not self._end_fail_step:
            return False
        
        # Add if not present
        if not self._has_step_in_list(self.steps, 'fail'):
            self.steps.append(self._end_fail_step)
        
        # Find and navigate
        for i, s in enumerate(self.steps):
            if s is self._end_fail_step or self._is_end_fail_step(s):
                self.current_step_index = i
                self.show_current_step()
                return True
        return False
    
    def set_welcome_step(self, step):
        """Set custom welcome step"""
        self._welcome_step = step
    
    def set_end_failed_step(self, step):
        """Set custom end failed step"""
        self._end_fail_step = step
    
    def set_end_success_step(self, step):
        """Set custom end success step"""
        self._end_success_step = step
    
    def set_steps(self, steps):
        """Set wizard steps (automatically adds welcome and end_success steps)"""
        # Build final steps list: welcome + user steps + end_success
        final_steps = []
        
        # Add welcome step if not already present
        if self._welcome_step:
            final_steps.append(self._welcome_step)
        
        # Add user steps
        final_steps.extend(steps)
        
        # Add end_success step if not already present
        if self._end_success_step:
            # Check if end_success_step is already in steps
            if not self._has_step_in_list(final_steps, 'success'):
                final_steps.append(self._end_success_step)
        
        self.steps = final_steps
        self.current_step_index = 0
        
        if self.steps:
            self.update_sidebar()
            self.show_current_step()
    
    def show_current_step(self):
        """Show current step"""
        if 0 <= self.current_step_index < len(self.steps):
            step = self.steps[self.current_step_index]
            step.render(self.content_panel)
            self.content_panel.Layout()
        
        self.update_sidebar()
        self.update_navigation()
    
    def update_navigation(self):
        """Update navigation button states"""
        current_step = None
        if 0 <= self.current_step_index < len(self.steps):
            current_step = self.steps[self.current_step_index]
        
        # Check if current step is end step
        is_end_fail = self._is_end_fail_step(current_step)
        is_end_success = self._is_end_success_step(current_step)
        
        # Handle end steps - show only Finish button
        if is_end_fail or is_end_success:
            self.back_btn.Hide()
            self.cancel_btn.Hide()
            self.next_btn.SetLabel("Finish")
            self.next_btn.Bind(wx.EVT_BUTTON, lambda e: self.Close())
            self.next_btn.Enable()
            return
        
        # Show buttons
        self.back_btn.Show()
        self.cancel_btn.Show()
        self.next_btn.SetLabel("Next >")
        self.next_btn.Bind(wx.EVT_BUTTON, self._on_next)
        
        # "Back" button - hide on first step, disable if process is running
        if self.current_step_index == 0:
            self.back_btn.Disable()
        else:
            self.back_btn.Enable()
            if current_step and current_step.status == StepStatus.RUNNING:
                self.back_btn.Disable()
        
        # "Next" button
        if self.current_step_index >= len(self.steps) - 1:
            self.next_btn.SetLabel("Finish")
            self.next_btn.Bind(wx.EVT_BUTTON, lambda e: self.Close())
            self.next_btn.Enable()
        else:
            # Check if process can proceed to next step
            if current_step and current_step.can_proceed():
                self.next_btn.Enable()
            else:
                # Process not yet completed, disable button
                self.next_btn.Disable()
    
    def _on_back(self, event):
        """Handle back button click"""
        if self.current_step_index > 0:
            current_step = self.steps[self.current_step_index]
            if current_step and current_step.status == StepStatus.RUNNING:
                return  # Cannot go back during process execution
            
            self.current_step_index -= 1
            self.show_current_step()
    
    def _on_next(self, event):
        """Handle next button click"""
        current_step = self.steps[self.current_step_index]
        
        # Check if can proceed
        if not current_step.can_proceed():
            return
        
        # If step completed with error, go to end_fail_step
        if current_step.is_failed():
            if self._navigate_to_fail_step():
                return
        
        # Go to next step
        if self.current_step_index < len(self.steps) - 1:
            self.current_step_index += 1
            self.show_current_step()
    
    def _on_cancel(self, event):
        """Handle cancel button click"""
        # Show confirmation dialog
        dlg = wx.MessageDialog(self, 
                              "Are you sure you want to cancel the wizard?",
                              "Cancel Wizard",
                              wx.YES_NO | wx.ICON_QUESTION)
        result = dlg.ShowModal()
        dlg.Destroy()
        
        if result == wx.ID_YES:
            current_step = None
            if 0 <= self.current_step_index < len(self.steps):
                current_step = self.steps[self.current_step_index]
            
            # Cancel current step's process if it's running
            if current_step and current_step.process:
                current_step.process.cancel()
            
            # Close wizard
            self.Close()
    
    def on_step_status_changed(self, step):
        """Called when step status changes"""
        # Check if step completed with error, show error
        if step.is_failed():
            if self._navigate_to_fail_step():
                return
        
        # Update navigation and sidebar
        self.update_navigation()
        self.update_sidebar()
    
    def _get_step_name(self, step):
        """Get display name for a step"""
        class_name = step.__class__.__name__
        # Convert CamelCase to Title Case
        name = re.sub(r'(?<!^)(?=[A-Z])', ' ', class_name)
        # Remove "Step" suffix if present
        if name.endswith(' Step'):
            name = name[:-5]
        return name
    
    def _get_step_status_icon(self, status):
        """Get icon/symbol for step status"""
        if status == StepStatus.SUCCESS:
            return "✓"
        elif status == StepStatus.FAILED:
            return "✗"
        elif status == StepStatus.RUNNING:
            return "⟳"
        else:  # PENDING
            return "○"
    
    def _get_step_status_color(self, status, is_current):
        """Get color for step status"""
        if is_current:
            return wx.Colour(0, 120, 212)  # Blue
        elif status == StepStatus.SUCCESS:
            return wx.Colour(16, 124, 16)  # Green
        elif status == StepStatus.FAILED:
            return wx.Colour(209, 52, 56)  # Red
        elif status == StepStatus.RUNNING:
            return wx.Colour(255, 170, 0)  # Orange
        else:  # PENDING
            return wx.Colour(102, 102, 102)  # Gray
    
    def _on_step_click(self, step_index):
        """Handle click on step in sidebar"""
        # Only allow navigation to completed steps or current step
        if step_index < 0 or step_index >= len(self.steps):
            return
        
        target_step = self.steps[step_index]
        current_step = self.steps[self.current_step_index] if self.current_step_index < len(self.steps) else None
        
        # Allow clicking on:
        # 1. Current step (no-op)
        # 2. Completed steps (SUCCESS or FAILED) - navigate back
        # 3. Don't allow clicking on future steps or running steps
        
        if step_index == self.current_step_index:
            return  # Already on this step
        
        if target_step.status == StepStatus.SUCCESS or target_step.status == StepStatus.FAILED:
            # Navigate to completed step
            if current_step and current_step.status == StepStatus.RUNNING:
                return  # Can't navigate during process execution
            self.current_step_index = step_index
            self.show_current_step()
    
    def update_sidebar(self):
        """Update the sidebar with current steps and statuses"""
        # Clear existing step widgets
        self.steps_list_panel.DestroyChildren()
        self.steps_list_sizer = wx.BoxSizer(wx.VERTICAL)
        self.steps_list_panel.SetSizer(self.steps_list_sizer)
        
        # Create widgets for each step
        for i, step in enumerate(self.steps):
            is_current = (i == self.current_step_index)
            step_name = self._get_step_name(step)
            status_icon = self._get_step_status_icon(step.status)
            status_color = self._get_step_status_color(step.status, is_current)
            
            # Create panel for step item
            step_panel = wx.Panel(self.steps_list_panel)
            # Use system colors
            if is_current:
                step_panel.SetBackgroundColour(wx.SystemSettings.GetColour(wx.SYS_COLOUR_HIGHLIGHT))
            else:
                step_panel.SetBackgroundColour(wx.SystemSettings.GetColour(wx.SYS_COLOUR_WINDOW))
            step_sizer = wx.BoxSizer(wx.HORIZONTAL)
            step_panel.SetSizer(step_sizer)
            
            # Status icon
            icon_label = wx.StaticText(step_panel, label=status_icon)
            icon_label.SetBackgroundColour(step_panel.GetBackgroundColour())
            icon_label.SetForegroundColour(status_color)
            step_sizer.Add(icon_label, 0, wx.ALL, 5)
            
            # Step number and name
            step_text = "{} {}".format(i + 1, step_name)
            name_label = wx.StaticText(step_panel, label=step_text)
            name_label.SetBackgroundColour(step_panel.GetBackgroundColour())
            if is_current:
                name_label.SetForegroundColour(wx.SystemSettings.GetColour(wx.SYS_COLOUR_HIGHLIGHTTEXT))
            step_sizer.Add(name_label, 1, wx.ALL | wx.EXPAND, 5)
            
            # Make clickable
            def make_click_handler(index):
                def handler(event):
                    self._on_step_click(index)
                return handler
            
            click_handler = make_click_handler(i)
            step_panel.Bind(wx.EVT_LEFT_DOWN, click_handler)
            icon_label.Bind(wx.EVT_LEFT_DOWN, click_handler)
            name_label.Bind(wx.EVT_LEFT_DOWN, click_handler)
            
            # Change cursor on hover
            def on_enter(e):
                if i != self.current_step_index:
                    step_panel.SetCursor(wx.Cursor(wx.CURSOR_HAND))
            def on_leave(e):
                step_panel.SetCursor(wx.Cursor(wx.CURSOR_ARROW))
            
            step_panel.Bind(wx.EVT_ENTER_WINDOW, on_enter)
            step_panel.Bind(wx.EVT_LEAVE_WINDOW, on_leave)
            
            self.steps_list_sizer.Add(step_panel, 0, wx.EXPAND | wx.ALL, 2)
        
        self.steps_list_panel.Layout()
        self.sidebar_panel.Layout()
    
    def RunWizard(self):
        """Show the wizard (for compatibility)"""
        self.Show()
        return True
    
    def ShowModal(self):
        """Show wizard as modal dialog"""
        return self.Show()
