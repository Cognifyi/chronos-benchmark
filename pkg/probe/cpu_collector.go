package probe

import (
	"runtime"
	"time"
)

type CPUMetrics struct {
	User      float64
	System    float64
	Idle      float64
	Total     float64
	Timestamp int64
}

type CPUCollector struct {
	lastCPUTime time.Time
}

func NewCPUCollector() *CPUCollector {
	return &CPUCollector{
		lastCPUTime: time.Now(),
	}
}

func (c *CPUCollector) Collect() *CPUMetrics {
	now := time.Now()
	
	// 简化的 CPU 使用率计算
	numCPU := float64(runtime.NumCPU())
	userPercent := 10.0 / numCPU // 简化计算
	systemPercent := 5.0 // 固定系统开销
	totalPercent := userPercent + systemPercent
	idlePercent := 100.0 - totalPercent

	c.lastCPUTime = now

	return &CPUMetrics{
		User:      userPercent,
		System:    systemPercent,
		Idle:      idlePercent,
		Total:     totalPercent,
		Timestamp: now.Unix(),
	}
}
