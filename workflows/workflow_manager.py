#!/usr/bin/env python3
"""
EasyClaw Workflow Manager
Manage and run industry-specific automation workflows
"""

import os
import sys
import yaml
import json
from datetime import datetime
from pathlib import Path

WORKFLOWS_DIR = Path.home() / ".easyclaw" / "workflows"
USER_CONFIG = Path.home() / ".easyclaw" / "config.yaml"

class WorkflowManager:
    """Manage EasyClaw workflows"""
    
    def __init__(self):
        self.workflows_dir = WORKFLOWS_DIR
        self.user_config = self._load_user_config()
        self.installed_workflows = self._load_installed_workflows()
    
    def _load_user_config(self):
        """Load user configuration"""
        if USER_CONFIG.exists():
            with open(USER_CONFIG) as f:
                return yaml.safe_load(f)
        return {
            "user_info": {
                "name": "User",
                "email": "",
                "industry": "sme_owner"
            },
            "defaults": {
                "timezone": "Asia/Kuala_Lumpur"
            }
        }
    
    def _load_installed_workflows(self):
        """Load list of installed workflows"""
        installed_file = self.workflows_dir / ".installed"
        if installed_file.exists():
            with open(installed_file) as f:
                return json.load(f)
        return {}
    
    def list_available_workflows(self):
        """List all available workflows by industry"""
        workflows = {}
        
        if not self.workflows_dir.exists():
            print("No workflows directory found. Run: claw workflow sync")
            return workflows
        
        for industry_dir in self.workflows_dir.iterdir():
            if industry_dir.is_dir() and not industry_dir.name.startswith('.'):
                industry = industry_dir.name
                workflows[industry] = []
                
                for wf_file in industry_dir.glob("*.yaml"):
                    try:
                        with open(wf_file) as f:
                            wf_data = yaml.safe_load(f)
                            workflows[industry].append({
                                "name": wf_data.get("name", wf_file.stem),
                                "description": wf_data.get("description", ""),
                                "version": wf_data.get("version", "1.0"),
                                "file": str(wf_file)
                            })
                    except Exception as e:
                        print(f"Error loading {wf_file}: {e}")
        
        return workflows
    
    def import_workflow(self, workflow_name, industry=None):
        """Import a workflow by name"""
        # Search in all industries if not specified
        if industry:
            search_dirs = [self.workflows_dir / industry]
        else:
            search_dirs = [d for d in self.workflows_dir.iterdir() if d.is_dir()]
        
        for search_dir in search_dirs:
            wf_file = search_dir / f"{workflow_name}.yaml"
            if wf_file.exists():
                try:
                    with open(wf_file) as f:
                        wf_data = yaml.safe_load(f)
                    
                    # Add to installed workflows
                    self.installed_workflows[workflow_name] = {
                        "file": str(wf_file),
                        "industry": wf_data.get("industry", "custom"),
                        "imported_at": datetime.now().isoformat()
                    }
                    
                    # Save installed list
                    self._save_installed_workflows()
                    
                    print(f"✅ Workflow '{workflow_name}' imported successfully!")
                    print(f"   Industry: {wf_data.get('industry', 'custom')}")
                    print(f"   Description: {wf_data.get('description', 'N/A')}")
                    return True
                    
                except Exception as e:
                    print(f"❌ Error importing workflow: {e}")
                    return False
        
        print(f"❌ Workflow '{workflow_name}' not found")
        return False
    
    def _save_installed_workflows(self):
        """Save installed workflows list"""
        installed_file = self.workflows_dir / ".installed"
        self.workflows_dir.mkdir(parents=True, exist_ok=True)
        with open(installed_file, 'w') as f:
            json.dump(self.installed_workflows, f, indent=2)
    
    def run_workflow(self, workflow_name, params=None, dry_run=False):
        """Run a workflow"""
        if workflow_name not in self.installed_workflows:
            print(f"❌ Workflow '{workflow_name}' not installed")
            print(f"   Run: claw workflow import {workflow_name}")
            return False
        
        wf_info = self.installed_workflows[workflow_name]
        wf_file = Path(wf_info["file"])
        
        try:
            with open(wf_file) as f:
                wf_data = yaml.safe_load(f)
            
            print(f"🚀 Running workflow: {wf_data.get('name', workflow_name)}")
            print(f"   Description: {wf_data.get('description', 'N/A')}")
            print(f"   Industry: {wf_data.get('industry', 'custom')}")
            print("")
            
            if dry_run:
                print("🔍 DRY RUN MODE - Simulating execution")
                print("")
            
            # Simulate workflow execution
            steps = wf_data.get('steps', {})
            for step_id, step in steps.items():
                print(f"  ▶️  Step {step_id}: {step.get('name', 'Unknown')}")
                
                if dry_run:
                    print(f"      [Would execute: {step.get('skill', step.get('action', 'N/A'))}]")
                else:
                    # In real implementation, this would execute the step
                    print(f"      [Executing...]")
                    # Simulate processing time
                    import time
                    time.sleep(0.5)
                    print(f"      ✅ Done")
            
            print("")
            print(f"✅ Workflow '{workflow_name}' completed!")
            return True
            
        except Exception as e:
            print(f"❌ Error running workflow: {e}")
            return False
    
    def list_installed(self):
        """List installed workflows"""
        if not self.installed_workflows:
            print("No workflows installed yet.")
            print("Run: claw workflow import <workflow-name>")
            return
        
        print("📋 Installed Workflows:")
        print("")
        for name, info in self.installed_workflows.items():
            print(f"  • {name}")
            print(f"    Industry: {info.get('industry', 'N/A')}")
            print(f"    Imported: {info.get('imported_at', 'N/A')}")
            print("")
    
    def show_workflow_info(self, workflow_name):
        """Show detailed workflow information"""
        # Search in available workflows
        for industry_dir in self.workflows_dir.iterdir():
            if not industry_dir.is_dir():
                continue
            
            wf_file = industry_dir / f"{workflow_name}.yaml"
            if wf_file.exists():
                try:
                    with open(wf_file) as f:
                        wf_data = yaml.safe_load(f)
                    
                    print(f"📖 Workflow: {wf_data.get('name', workflow_name)}")
                    print(f"   Version: {wf_data.get('version', 'N/A')}")
                    print(f"   Industry: {wf_data.get('industry', 'N/A')}")
                    print(f"   Description: {wf_data.get('description', 'N/A')}")
                    print(f"   Author: {wf_data.get('author', 'N/A')}")
                    print("")
                    
                    trigger = wf_data.get('trigger', {})
                    print(f"   Trigger: {trigger.get('type', 'manual')}")
                    if trigger.get('type') == 'cron':
                        print(f"   Schedule: {trigger.get('schedule', 'N/A')}")
                    print("")
                    
                    print("   Steps:")
                    steps = wf_data.get('steps', {})
                    for step_id, step in steps.items():
                        print(f"      {step_id}. {step.get('name', 'Unknown')}")
                        if 'skill' in step:
                            print(f"         Skill: {step['skill']}")
                    
                    print("")
                    
                    if workflow_name in self.installed_workflows:
                        print("   Status: ✅ Installed")
                    else:
                        print("   Status: ⏳ Not installed")
                        print(f"   Install: claw workflow import {workflow_name}")
                    
                    return
                    
                except Exception as e:
                    print(f"Error reading workflow: {e}")
                    return
        
        print(f"❌ Workflow '{workflow_name}' not found")


def main():
    """Main CLI entry point"""
    if len(sys.argv) < 2:
        print("EasyClaw Workflow Manager")
        print("")
        print("Usage: python workflow_manager.py <command> [options]")
        print("")
        print("Commands:")
        print("  list              List available workflows")
        print("  installed         List installed workflows")
        print("  import <name>    Import a workflow")
        print("  run <name>       Run a workflow")
        print("  info <name>      Show workflow details")
        print("")
        return
    
    command = sys.argv[1]
    manager = WorkflowManager()
    
    if command == "list":
        workflows = manager.list_available_workflows()
        if workflows:
            print("📋 Available Workflows by Industry:")
            print("")
            for industry, wfs in workflows.items():
                print(f"  🏭 {industry.replace('_', ' ').title()}")
                for wf in wfs:
                    print(f"     • {wf['name']}")
                    print(f"       {wf['description']}")
                print("")
    
    elif command == "installed":
        manager.list_installed()
    
    elif command == "import":
        if len(sys.argv) < 3:
            print("Usage: import <workflow-name>")
            return
        manager.import_workflow(sys.argv[2])
    
    elif command == "run":
        if len(sys.argv) < 3:
            print("Usage: run <workflow-name> [--dry-run]")
            return
        dry_run = "--dry-run" in sys.argv
        manager.run_workflow(sys.argv[2], dry_run=dry_run)
    
    elif command == "info":
        if len(sys.argv) < 3:
            print("Usage: info <workflow-name>")
            return
        manager.show_workflow_info(sys.argv[2])
    
    else:
        print(f"Unknown command: {command}")
        print("Run without arguments for help")


if __name__ == "__main__":
    main()
