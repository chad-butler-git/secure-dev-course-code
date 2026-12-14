// OWASP Top 10:2025 A02 Security Misconfiguration
// fixed version, shown on screen.
// Snippet, not a complete program.

@Bean
SecurityFilterChain actuator(HttpSecurity http)
        throws Exception {
    http.securityMatcher(
            EndpointRequest.toAnyEndpoint())
        .authorizeHttpRequests(auth -> auth
            .requestMatchers(
                EndpointRequest.to("health"))
            .permitAll()
            .anyRequest().hasRole("OPS"));
    return http.build();
}
