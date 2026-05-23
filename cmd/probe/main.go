package main

import (
	"context"
	"io"
	"log"
	"net"
	"os"
	"os/signal"
	"syscall"
	"time"

	chaos "github.com/Cognifyi/chronos-benchmark/proto"
	"github.com/Cognifyi/chronos-benchmark/pkg/probe"
	"google.golang.org/grpc"
)

type server struct {
	chaos.UnimplementedProbeServiceServer
	collector *probe.MetricsCollector
	probeID    string
}

func (s *server) StreamMetrics(stream chaos.ProbeService_StreamMetricsServer) error {
	// 这是一个双向流，客户端发送 Metric，服务端返回 ControlCommand
	for {
		metric, err := stream.Recv()
		if err == io.EOF {
			return nil
		}
		if err != nil {
			return err
		}
		
		log.Printf("Received metric: %v", metric)
		
		// 发送控制命令作为响应
		command := &chaos.ControlCommand{
			Type:      chaos.CommandType_RESTART,
			Params:    map[string]string{"service": "test"},
			TimeoutMs: 5000,
		}

		if err := stream.Send(command); err != nil {
			log.Printf("Failed to send command: %v", err)
			return err
		}
	}
}

func (s *server) HealthCheck(ctx context.Context, req *chaos.HealthRequest) (*chaos.HealthResponse, error) {
	return &chaos.HealthResponse{
		Status:   chaos.HealthStatus_HEALTHY,
		Message:  "Service is healthy",
		Timestamp: time.Now().Unix(),
	}, nil
}

func (s *server) ExecuteAction(ctx context.Context, req *chaos.ActionRequest) (*chaos.ActionResponse, error) {
	return &chaos.ActionResponse{
		Success:         false,
		Message:         "Not implemented",
		ExecutionTimeMs: 0,
	}, nil
}

func main() {
	lis, err := net.Listen("tcp", ":50051")
	if err != nil {
		log.Fatalf("Failed to listen: %v", err)
	}

	collector := probe.NewMetricsCollector()
	s := grpc.NewServer()
	chaos.RegisterProbeServiceServer(s, &server{
		collector: collector,
		probeID:   "probe-1",
	})

	// Graceful shutdown
	go func() {
		sigchan := make(chan os.Signal, 1)
		signal.Notify(sigchan, syscall.SIGINT, syscall.SIGTERM)
		<-sigchan
		log.Println("Shutting down gracefully...")
		s.GracefulStop()
	}()

	log.Println("Starting gRPC server on :50051")
	if err := s.Serve(lis); err != nil {
		log.Fatalf("Failed to serve: %v", err)
	}
}
