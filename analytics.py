"""
Advanced Analytics System
Tracks performance, metrics, and generates insights
"""

import time
import json
from datetime import datetime
from collections import defaultdict

class AnalyticsSystem:
    def __init__(self):
        self.metrics = defaultdict(lambda: {
            "tasks": 0,
            "total_time": 0,
            "successes": 0,
            "failures": 0,
            "tokens_used": 0,
            "response_times": []
        })
        self.history = []
        self.start_time = datetime.now()
    
    def track(self, agent_name: str, start_time: float, success: bool = True, tokens: int = 0):
        """Track an agent's performance"""
        elapsed = time.time() - start_time
        metric = self.metrics[agent_name]
        
        metric["tasks"] += 1
        metric["total_time"] += elapsed
        metric["response_times"].append(elapsed)
        
        if success:
            metric["successes"] += 1
        else:
            metric["failures"] += 1
        
        metric["tokens_used"] += tokens
        
        self.history.append({
            "agent": agent_name,
            "time": elapsed,
            "success": success,
            "timestamp": datetime.now().isoformat()
        })
    
    def get_agent_stats(self, agent_name: str):
        """Get statistics for a specific agent"""
        if agent_name not in self.metrics:
            return {"error": "Agent not found"}
        
        metric = self.metrics[agent_name]
        total_tasks = metric["tasks"]
        
        if total_tasks == 0:
            return {"error": "No tasks completed"}
        
        avg_time = metric["total_time"] / total_tasks
        success_rate = (metric["successes"] / total_tasks) * 100
        
        return {
            "tasks": total_tasks,
            "avg_time": f"{avg_time:.2f}s",
            "success_rate": f"{success_rate:.1f}%",
            "total_time": f"{metric['total_time']:.2f}s",
            "tokens_used": metric["tokens_used"],
            "failures": metric["failures"]
        }
    
    def get_full_report(self):
        """Get complete performance report"""
        report = {
            "summary": {
                "total_agents": len(self.metrics),
                "total_tasks": sum(m["tasks"] for m in self.metrics.values()),
                "total_time": f"{sum(m['total_time'] for m in self.metrics.values()):.2f}s",
                "uptime": str(datetime.now() - self.start_time)
            },
            "agents": {}
        }
        
        for agent in self.metrics:
            report["agents"][agent] = self.get_agent_stats(agent)
        
        return report
    
    def get_best_agent(self):
        """Find the fastest and most accurate agent"""
        best_speed = None
        best_accuracy = None
        
        for agent, metric in self.metrics.items():
            if metric["tasks"] > 0:
                avg_time = metric["total_time"] / metric["tasks"]
                success_rate = (metric["successes"] / metric["tasks"]) * 100
                
                if best_speed is None or avg_time < best_speed[1]:
                    best_speed = (agent, avg_time)
                if best_accuracy is None or success_rate > best_accuracy[1]:
                    best_accuracy = (agent, success_rate)
        
        return {
            "fastest": {"agent": best_speed[0], "avg_time": f"{best_speed[1]:.2f}s"} if best_speed else None,
            "most_accurate": {"agent": best_accuracy[0], "accuracy": f"{best_accuracy[1]:.1f}%"} if best_accuracy else None
        }

analytics = AnalyticsSystem()