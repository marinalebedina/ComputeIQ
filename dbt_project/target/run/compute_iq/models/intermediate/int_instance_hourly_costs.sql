
      
        delete from "computeiq"."analytics"."int_instance_hourly_costs" as DBT_INTERNAL_DEST
        where (instance_id, timestamp) in (
            select distinct instance_id, timestamp
            from "int_instance_hourly_costs__dbt_tmp230020941186" as DBT_INTERNAL_SOURCE
        );

    

    insert into "computeiq"."analytics"."int_instance_hourly_costs" ("instance_id", "timestamp", "instance_type", "cpu_count", "gpu_count", "hourly_cost")
    (
        select "instance_id", "timestamp", "instance_type", "cpu_count", "gpu_count", "hourly_cost"
        from "int_instance_hourly_costs__dbt_tmp230020941186"
    )
  