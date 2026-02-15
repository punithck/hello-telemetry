# 1. Build stage: compile the Go service
FROM golang:1.24 AS builder

# Create app directory
WORKDIR /app

# Copy go.mod and go.sum first (for caching)
COPY go.mod go.sum ./

# Download dependencies
RUN go mod download

# Copy all source code
COPY . .

# Build the Go binary
RUN CGO_ENABLED=0 GOOS=linux GOARCH=amd64 go build -o app .

# 2. Final stage: small runtime image
FROM scratch

# Copy the compiled binary
COPY --from=builder /app/app /app/app

# Expose the HTTP port used by your service
EXPOSE 8080

# Run the application
ENTRYPOINT ["/app/app"]