"""
Advanced Memory System
Stores, retrieves, and learns from past projects
"""

import pickle
import json
from datetime import datetime
from typing import List, Dict, Any

class AdvancedMemory:
    def __init__(self, memory_file="project_memory.pkl"):
        self.memory_file = memory_file
        self.projects = self.load_memory()
    
    def load_memory(self):
        try:
            with open(self.memory_file, 'rb') as f:
                return pickle.load(f)
        except (FileNotFoundError, EOFError):
            return []
    
    def save_memory(self):
        with open(self.memory_file, 'wb') as f:
            pickle.dump(self.projects, f)
    
    def add_project(self, project_data):
        """Add a new project to memory"""
        project_data["timestamp"] = datetime.now().isoformat()
        project_data["id"] = len(self.projects) + 1
        self.projects.append(project_data)
        self.save_memory()
        return project_data["id"]
    
    def search_by_keywords(self, query: str, limit: int = 5) -> List[Dict]:
        """Search projects by keyword matching"""
        keywords = set(query.lower().split())
        results = []
        
        for project in self.projects:
            project_text = project.get("request", "") + " " + project.get("output", "")
            project_keywords = set(project_text.lower().split())
            score = len(keywords.intersection(project_keywords))
            
            if score > 0:
                results.append({
                    "project": project,
                    "score": score
                })
        
        results.sort(key=lambda x: x["score"], reverse=True)
        return [r["project"] for r in results[:limit]]
    
    def get_statistics(self):
        """Get memory statistics"""
        return {
            "total_projects": len(self.projects),
            "oldest_project": self.projects[0]["timestamp"] if self.projects else None,
            "newest_project": self.projects[-1]["timestamp"] if self.projects else None,
            "unique_requests": len(set(p.get("request", "") for p in self.projects))
        }
    
    def clear_memory(self):
        """Clear all memory"""
        self.projects = []
        self.save_memory()
    
    def export_memory(self, filename="memory_export.json"):
        """Export memory to JSON"""
        with open(filename, 'w') as f:
            json.dump(self.projects, f, indent=2)
        return filename

memory_system = AdvancedMemory()