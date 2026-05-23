package probe

import (
	"runtime"
	"time"
)

type MemoryMetrics struct {
	Total     uint64
	Used      uint64
	Free      uint64
	Cached    uint64
	Available uint64
	UsagePercent float64
	Timestamp int64
}

type NetworkMetrics struct {
	BytesReceived uint64
	BytesSent     uint64
	PacketsReceived uint64
	PacketsSent     uint64
	ErrorsReceived  uint64
	ErrorsSent      uint64
	Timestamp      int64
}

type DiskMetrics struct {
	Total     uint64
	Used      uint64
	Free      uint64
	UsagePercent float64
	ReadRate  float64
	WriteRate float64
	Timestamp int64
}

type MetricsCollector struct {
	cpuCollector    *CPUCollector
	lastNetworkTime time.Time
	lastNetworkStats *NetworkMetrics
	lastDiskTime    time.Time
	lastDiskStats   *DiskMetrics
}

func NewMetricsCollector() *MetricsCollector {
	return &MetricsCollector{
		cpuCollector: NewCPUCollector(),
	}
}

func (m *MetricsCollector) CollectMemory() *MemoryMetrics {
	var memStats runtime.MemStats
	runtime.ReadMemStats(&memStats)

	used := memStats.Alloc
	total := memStats.Sys
	free := total - used
	cached := memStats.HeapInuse
	available := free + cached
	usagePercent := float64(used) / float64(total) * 100

	return &MemoryMetrics{
		Total:     total,
		Used:      used,
		Free:      free,
		Cached:    cached,
		Available: available,
		UsagePercent: usagePercent,
		Timestamp: time.Now().Unix(),
	}
}

func (m *MetricsCollector) CollectNetwork() *NetworkMetrics {
	// Simplified network metrics collection
	// In production, use /proc/net/dev or similar
	now := time.Now()
	
	return &NetworkMetrics{
		BytesReceived:  0,
		BytesSent:      0,
		PacketsReceived: 0,
		PacketsSent:    0,
		ErrorsReceived: 0,
		ErrorsSent:     0,
		Timestamp:      now.Unix(),
	}
}

func (m *MetricsCollector) CollectDisk() *DiskMetrics {
	// Simplified disk metrics collection
	// In production, use syscall.Statfs or similar
	now := time.Now()
	
	return &DiskMetrics{
		Total:        0,
		Used:         0,
		Free:         0,
		UsagePercent: 0,
		ReadRate:     0,
		WriteRate:    0,
		Timestamp:    now.Unix(),
	}
}

func (m *MetricsCollector) CollectCPU() *CPUMetrics {
	return m.cpuCollector.Collect()
}
