# wx-wizard

Library for creating general wizards based on wxPython.

## Installation

### Install from PyPI

```bash
pip install wx-wizard
```

### Install from source

1. Clone the repository or download the source code:
```bash
git clone https://github.com/OrelSokolov/wx-wizard.git
cd wx-wizard
```

2. Install the project in development mode:
```bash
pip install -e .
```

Or install normally:
```bash
pip install .
```

### Requirements

- Python >= 3.7
- wxPython >= 4.0.0

## Quick Start

```python
import wx
from wx_wizard import WizardApp, WizardStep, WizardConfig

# Create configuration (optional)
config = WizardConfig(
    wizard_name="My Wizard",
    wizard_version="1.0.0",
    short_description="Setup Wizard",
    long_description="This wizard helps you configure the application."
)

class MyStep(WizardStep):
    def create_content(self, content_panel):
        # Create step content using wx widgets
        label = wx.StaticText(content_panel, label="Hello World")
        self.content_panel_sizer.Add(label, 0, wx.ALL, 10)
    
    def create_process(self):
        # Return WizardProcess or None
        return None

app = wx.App()
wizard = WizardApp(None, config=config)

steps = [
    MyStep(wizard),
]

wizard.set_steps(steps)
wizard.RunWizard()
app.MainLoop()
```

## Examples

See `demo/example.py` for a complete usage example.

## License

Apache 2.0

